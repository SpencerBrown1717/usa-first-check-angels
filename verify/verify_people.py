#!/usr/bin/env python3
"""Re-runnable person/email verification for the Orion lead lists.

Profiles (--profile): angels, lead, bay, founders (column mappings below).

What it checks, per row:
  1. Name: re-fetches the row's identity source page (the network's own team
     page, the person's own site, or the OpenVC profile) and confirms the
     person's name appears on it today.
  2. LinkedIn: confirms the row's LinkedIn slug is linked from that same page.
  3. Email: re-fetches email_source_url and confirms the address is printed
     there (incl. Cloudflare-obfuscated and "[at]" forms), checks the domain
     has MX records. Deliverability (SMTP-level) results from a paid
     validator are merged in from verify/email_validation.csv when present.

It never guesses emails and never sends email.

Results are cached in verify/angel_verification.csv keyed by
(name, linkedin, email). On a rerun only rows not yet in the cache (the new
daily rows) are fetched, unless --recheck is passed.

Usage:
  python3 verify/verify_people.py --repo . [--recheck]
Writes:
  verify/angel_verification.csv  (one row per person, with status + evidence)
  and adds verify_status / verify_detail / verify_source_url / verified_at
  columns to every angel_investors_*.csv in place.
"""
import argparse, csv, glob, html, json, os, re, sys, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import unquote, urlparse

import requests

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
HONORIFICS = {"dr", "mr", "mrs", "ms", "prof", "sir", "dame", "phd", "md",
              "mba", "jr", "sr", "ii", "iii", "iv", "cfa", "cpa", "esq"}
# hosts that rate-limit bursts: one request at a time with a pause (seconds)
SLOW_HOSTS = {"www.openvc.app": 2.0, "openvc.app": 2.0}
VERIFY_COLS = ["verify_status", "verify_detail", "verify_source_url", "verified_at"]


TRANSLIT = str.maketrans({"ı": "i", "İ": "I", "ø": "o", "Ø": "O", "ł": "l", "Ł": "L",
                          "ß": "ss", "æ": "ae", "Æ": "AE", "œ": "oe", "đ": "d", "Đ": "D",
                          "þ": "th", "ð": "d"})


def norm(s):
    s = html.unescape(s or "").translate(TRANSLIT)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " " + s.strip() + " "


def page_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    return norm(raw)


def name_tokens(name):
    toks = [t for t in norm(name).split() if t not in HONORIFICS and len(t) > 1]
    return toks


def name_on_page(name, text):
    toks = name_tokens(name)
    if not toks:
        return None
    full = " " + " ".join(toks) + " "
    if full in text:
        return "full_name"
    first, last = toks[0], toks[-1]
    # reversed order (Last First) or first + last within a short window
    if f" {last} {first} " in text:
        return "full_name_reversed"
    for m in re.finditer(rf" {re.escape(first)} ", text):
        if f" {last} " in text[m.start(): m.start() + 60]:
            return "first_last_nearby"
    return None


def li_slug(url):
    m = re.search(r"linkedin\.com/in/([^/?#]+)", url or "", re.I)
    return unquote(m.group(1)).lower().rstrip("/") if m else None


def decode_cf(hexstr):
    k = int(hexstr[:2], 16)
    return "".join(chr(int(hexstr[i:i + 2], 16) ^ k) for i in range(2, len(hexstr), 2))


def emails_in(raw):
    found = set(e.lower() for e in re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", html.unescape(raw)))
    for h in re.findall(r'data-cfemail="([0-9a-fA-F]+)"', raw):
        try:
            found.add(decode_cf(h).lower())
        except Exception:
            pass
    for h in re.findall(r"/cdn-cgi/l/email-protection#([0-9a-fA-F]+)", raw):
        try:
            found.add(decode_cf(h).lower())
        except Exception:
            pass
    t = html.unescape(raw)
    for a, b in re.findall(r"([\w.+-]+)\s*[\[\(]\s*at\s*[\]\)]\s*([\w-]+(?:\s*[\[\(]?\s*dot\s*[\]\)]?\s*[\w-]+)+)", t, re.I):
        dom = re.sub(r"\s*[\[\(]?\s*dot\s*[\]\)]?\s*", ".", b, flags=re.I)
        found.add(f"{a}@{dom}".lower())
    return found


def has_mx(domain):
    try:
        r = requests.get("https://dns.google/resolve", params={"name": domain, "type": "MX"}, timeout=15)
        ans = r.json().get("Answer") or []
        return any(a.get("type") == 15 for a in ans)
    except Exception:
        return None


class Fetcher:
    """Caches pages; at most 2 requests in flight per host; backs off on 429."""

    def __init__(self):
        import threading
        self.cache = {}
        self.lock = threading.Lock()
        self.hosts = {}
        self.dead = set()  # hosts that stalled or refused connections; skip their other pages
        self.slow = set()  # hosts with a page over 25s; their guessed team pages are skipped
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})

    def _sem(self, url):
        import threading
        h = urlparse(url).netloc
        with self.lock:
            if h not in self.hosts:
                self.hosts[h] = threading.Semaphore(1 if h in SLOW_HOSTS else 2)
            return self.hosts[h]

    def get(self, url):
        if url in self.cache:
            return self.cache[url]
        out = (None, None)
        with self._sem(url):
            h = urlparse(url).netloc
            if h in self.dead:
                self.cache[url] = ("host unreachable earlier in this run", None)
                return self.cache[url]
            if h in self.slow and urlparse(url).path.strip("/") in {t.strip("/") for t in TEAM_PATHS}:
                self.cache[url] = ("host too slow earlier in this run", None)
                return self.cache[url]
            if h in SLOW_HOSTS:
                time.sleep(SLOW_HOSTS[h])
            t_start = time.time()
            for attempt in range(5 if h in SLOW_HOSTS else 2):  # fail fast on dead hosts
                try:
                    box = {}

                    def _go():
                        try:
                            r = self.s.get(url, timeout=(10, 20), allow_redirects=True, stream=True)
                            ct = r.headers.get("Content-Type", "").lower()
                            buf, t0 = b"", time.time()
                            if r.status_code < 400 and ("html" in ct or "text" in ct or "json" in ct or not ct):
                                for chunk in r.iter_content(65536):  # cap size and time
                                    buf += chunk
                                    if len(buf) > 4_000_000 or time.time() - t0 > 40:
                                        break
                            r.close()
                            box["r"] = (r, ct, buf)
                        except Exception as e:
                            box["e"] = e

                    import threading
                    th = threading.Thread(target=_go, daemon=True)
                    th.start()
                    th.join(60)  # a server can stall a TLS handshake or trickle bytes past every socket timeout
                    if "e" in box:
                        raise box["e"]
                    if "r" not in box:
                        raise TimeoutError("no complete response in 60s")
                    r, ct, buf = box["r"]
                    enc = r.encoding if "charset" in ct and r.encoding else "utf-8"  # latin-1 default garbles names
                    try:
                        txt = buf.decode(enc, errors="replace")
                    except LookupError:
                        txt = buf.decode("utf-8", errors="replace")
                    out = (r.status_code, txt if r.status_code < 400 else None)
                    if r.status_code == 429 or r.status_code >= 500:
                        ra = r.headers.get("Retry-After", "")
                        time.sleep(int(ra) if ra.isdigit() and int(ra) < 60 else 4 * 2 ** attempt)
                        continue
                    break
                except Exception as e:
                    out = (str(e)[:80], None)
                    if h not in SLOW_HOSTS and (isinstance(e, TimeoutError) or "Max retries" in str(e) or "timed out" in str(e)):
                        self.dead.add(h)
                        break
                    time.sleep(3 * (attempt + 1))
            if h not in SLOW_HOSTS and time.time() - t_start > 25:
                self.slow.add(h)
        self.cache[url] = out
        return out


def _after(prefix_re, val):
    m = re.search(prefix_re, val or "")
    return m.group(1).rstrip(".;,)") if m else None


def src_angels(r):
    out = []
    u = _after(r"\(linked from (\S+?)\)", r.get("linkedin_source"))
    if u: out.append((u, "network or own page"))
    u = _after(r"membership sourced from (\S+)", r.get("notes"))
    if u: out.append((u, "network page"))
    u = _after(r"\(linked from (\S+?)\)", r.get("x_source"))
    if u: out.append((u, "own page"))
    if r.get("email_source_url") and r.get("email_tier") == "verified":
        out.append((r["email_source_url"], "email page"))
    if not out and r.get("openvc_profile"):
        out.append((r["openvc_profile"], "openvc"))
    return out


def src_lead(r):
    return [(r.get("firm_team_page"), "firm team page"), (r.get("deal1_url"), "deal announcement"),
            (r.get("deal2_url"), "deal announcement"),
            (r.get("email_source_url") if r.get("email_tier") == "verified" else None, "email page")]


def src_bay(r):
    out = []
    for col in ("linkedin_source", "x_source"):
        u = _after(r"(?:fund_page|own_profile):(\S+)", r.get(col))
        if u: out.append((u, "fund or own page"))
    if r.get("email_source_url"):
        out.append((r["email_source_url"], "fund page"))
    for col in ("deals_source_url",):
        if r.get(col): out.append((r[col], "fund portfolio page"))
    if r.get("fund_website"):
        out.append((r["fund_website"], "fund site"))
    return out


TEAM_PATHS = ("team", "people", "our-team", "about", "about-us", "who-we-are", "team/", "people/")


def team_pages(srcs):
    """Same-domain team pages to try when a source is only a firm's home page."""
    out, seen = [], set()
    for u, _ in srcs:
        pu = urlparse(u)
        if pu.path.strip("/") or not pu.netloc or pu.netloc in seen:
            continue
        seen.add(pu.netloc)
        out += [(f"{pu.scheme}://{pu.netloc}/{t}", "firm team page") for t in TEAM_PATHS]
    return out


def src_founders(r):
    return [(r.get("announcement_url"), "funding announcement"), (r.get("founder_source_url"), "company site"),
            (r.get("founder_email_source_url"), "email page")]


def src_usa_fc(r):
    out = []
    tier = (r.get("email_tier") or "").lower()
    if r.get("email_source_url") and "verified" in tier and "unverified" not in tier:
        out.append((r["email_source_url"], "own site"))
    if r.get("angel_source_profile"):
        out.append((r["angel_source_profile"], "directory"))
    return out


def src_bay_fc(r):
    out = []
    tier = (r.get("email_tier") or "").lower()
    src = r.get("source_url") or ""
    if "sandhillangels.com" in src:
        out.append((src, "network page"))
    if r.get("email_source_url") and "verified" in tier and "unverified" not in tier:
        out.append((r["email_source_url"], "own or firm page"))
    for w in re.split(r"[;\s,]+", r.get("websites_on_profile") or ""):
        if w.startswith("http"):
            out.append((w, "own site listed on profile"))
    if "superscout.co" in src:
        out.append((src, "directory"))
    return out


def src_prospects(r):
    out = []
    if r.get("email_source_url"):
        out.append((r["email_source_url"], "page the email came from"))
    if r.get("company_domain"):
        out.append(("https://" + r["company_domain"].strip().strip("/") + "/", "company site"))
    return out


PROFILES = {
    "angels": dict(glob="angel_investors_*.csv", name="name", email="email", tier="email_tier",
                   esrc="email_source_url", linkedin="linkedin", sources=src_angels),
    "lead": dict(glob="lead_round_investors_*.csv", name="name", email="email", tier="email_tier",
                 esrc="email_source_url", linkedin="linkedin", sources=src_lead),
    "bay": dict(glob="bay-area-*.csv", name="name", email="email", tier="email_tier",
                esrc="email_source_url", linkedin="linkedin", sources=src_bay),
    "founders": dict(glob="funded-founders-orion_*.csv", name="founder_name", email="founder_email",
                     tier="founder_email_tier", esrc="founder_email_source_url", linkedin="founder_linkedin",
                     sources=src_founders, partner=("partner_name", "announcement_url")),
    "prospects": dict(glob="verify/prospects_input.csv", name="name", email="email", tier="email_tier",
                      esrc="email_source_url", linkedin="linkedin", sources=src_prospects),
    "usa_fc": dict(glob="usa_first_check_angels_*.csv", name="name", email="email", tier="email_tier",
                   esrc="email_source_url", linkedin="linkedin_url", sources=src_usa_fc),
    "bay_fc": dict(glob="bay-area-first-check-angels_*.csv", name="name", email="email", tier="email_tier",
                   esrc="email_source_url", linkedin="linkedin", sources=src_bay_fc),
}
P = PROFILES["angels"]


def check_row(row, F, mx_cache):
    name = row[P["name"]]
    srcs = [(u, k) for u, k in P["sources"](row) if u and u.startswith("http") and "linkedin.com" not in urlparse(u).netloc]
    detail, status, used = [], None, ""
    if not srcs:
        lone = any("linkedin.com" in (row.get(c) or "") for c in ("source_url", "linkedin_source", "linkedin"))
        return dict(verify_status="unverifiable", verify_source_url="",
                    verify_detail="only source is a LinkedIn profile, which can't be fetched" if lone else "no source page on row")
    reached, raws = [], []
    for u, kind in srcs:
        code, raw = F.get(u)
        if raw is None:
            continue
        reached.append(u)
        raws.append(raw)
        how = name_on_page(name, page_text(raw))
        if how:
            used = u
            if kind in ("openvc", "directory"):
                status = "listed_only"
                detail.append(f"name on {'OpenVC' if kind == 'openvc' else urlparse(u).netloc} directory profile ({how}); no identity-confirmed own or network page")
            else:
                status = "verified"
                detail.append(f"name on {kind} ({how})")
            break
    if status is None:
        for u, kind in team_pages(srcs):
            code, raw = F.get(u)
            if raw is None:
                continue
            how = name_on_page(name, page_text(raw))
            if how:
                reached.append(u); raws.append(raw)
                used, status = u, "verified"
                detail.append(f"name on {kind} ({how})")
                break
    if status is None:
        status = "unverifiable"
        used = reached[0] if reached else srcs[0][0]
        detail.append("name not found on source page today" if reached else
                      f"source page unreachable ({F.get(srcs[0][0])[0]})")
    slug = li_slug(row.get(P["linkedin"]))
    if slug and raws:
        if any(slug in unquote(rw).lower() for rw in raws):
            detail.append("linkedin linked from page")
        else:
            detail.append("linkedin NOT on page")
            if status == "verified":
                status = "unverifiable"
    if P.get("partner"):
        pcol, pucol = P["partner"]
        pn, pu = row.get(pcol), row.get(pucol)
        if pn and pu:
            c, rw = F.get(pu)
            if rw is not None:
                detail.append("partner " + ("named on announcement" if name_on_page(pn, page_text(rw)) else "NOT found on announcement"))
    em = (row.get(P["email"]) or "").strip().lower()
    if em:
        esrc = row.get(P["esrc"]) or ""
        ecode, eraw = F.get(esrc) if esrc.startswith("http") else (None, None)
        on_page = bool(eraw) and em in emails_in(eraw)
        dom = em.split("@")[-1]
        if dom not in mx_cache:
            mx_cache[dom] = has_mx(dom)
        detail.append(f"email {'on' if on_page else 'NOT on'} source page; MX {'ok' if mx_cache[dom] else 'missing' if mx_cache[dom] is False else 'unknown'}")
        tier = (row.get(P["tier"]) or "").lower()
        if not on_page and "verified" in tier and "unverified" not in tier and status == "verified":
            status = "unverifiable"
    return dict(verify_status=status, verify_detail="; ".join(detail), verify_source_url=used)


def key(row):
    return "|".join([norm(row[P["name"]]).strip(), (row.get(P["linkedin"]) or "").lower(),
                     (row.get(P["email"]) or "").lower()])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--profile", default="angels", choices=sorted(PROFILES))
    ap.add_argument("--recheck", action="store_true")
    ap.add_argument("--recheck-unverifiable", action="store_true",
                    help="re-run rows whose last status was unverifiable or listed_only")
    ap.add_argument("--recheck-status", default="",
                    help="comma list of statuses to re-run, e.g. unverifiable")
    ap.add_argument("--workers", type=int, default=12)
    a = ap.parse_args()
    global P
    P = PROFILES[a.profile]
    os.chdir(a.repo)
    cache_path = "verify/angel_verification.csv" if a.profile == "angels" else f"verify/{a.profile}_verification.csv"
    cache = {}
    if os.path.exists(cache_path) and not a.recheck:
        for r in csv.DictReader(open(cache_path, newline="")):
            if a.recheck_unverifiable and r.get("verify_status") in ("unverifiable", "listed_only"):
                continue
            if r.get("verify_status") in [x for x in a.recheck_status.split(",") if x]:
                continue
            cache[r["key"]] = r
    files = sorted(glob.glob(P["glob"]))
    table = []
    for f in files:
        rows = list(csv.DictReader(open(f, newline="")))
        table.append((f, rows))
    todo = [r for _, rows in table for r in rows if key(r) not in cache]
    print(f"{sum(len(r) for _, r in table)} rows, {len(todo)} to check", file=sys.stderr)
    F, mx = Fetcher(), {}
    today = time.strftime("%Y-%m-%d")

    def save_cache():
        os.makedirs("verify", exist_ok=True)
        tmp = cache_path + ".tmp"
        with open(tmp, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["key", "name"] + VERIFY_COLS)
            w.writeheader()
            for k in sorted(cache):
                w.writerow({c: cache[k].get(c, "") for c in ["key", "name"] + VERIFY_COLS})
        os.replace(tmp, cache_path)

    # work in chunks and checkpoint the cache, so an interrupted run resumes where it stopped
    CHUNK = int(os.environ.get("VERIFY_CHUNK", "150"))  # bigger chunks with more workers suit long lists
    for i in range(0, len(todo), CHUNK):
        part = todo[i:i + CHUNK]
        srcs = sorted({u for r in part for u, _ in P["sources"](r) if u and u.startswith("http")} |
                      {r[P["esrc"]] for r in part if r.get(P["email"]) and (r.get(P["esrc"]) or "").startswith("http")})
        with ThreadPoolExecutor(a.workers) as ex:
            list(ex.map(F.get, srcs))
        with ThreadPoolExecutor(a.workers) as ex:
            results = list(ex.map(lambda r: check_row(r, F, mx), part))
        for r, res in zip(part, results):
            res["verified_at"] = today
            cache[key(r)] = {"key": key(r), "name": r[P["name"]], **res}
        save_cache()
        F.cache.clear()  # keep memory flat on long lists
        print(f"checked {min(i + CHUNK, len(todo))}/{len(todo)}", file=sys.stderr, flush=True)
    # merge paid deliverability results if present
    ev = {}
    if os.path.exists("verify/email_validation.csv"):
        for r in csv.DictReader(open("verify/email_validation.csv", newline="")):
            ev[r["email"].lower()] = r
    save_cache()
    for f, rows in table:
        if not rows:
            continue
        fields = [c for c in rows[0].keys() if c not in VERIFY_COLS + ["email_deliverability"]]
        fields += ["email_deliverability"] + VERIFY_COLS
        for r in rows:
            c = cache[key(r)]
            for col in VERIFY_COLS:
                r[col] = c.get(col, "")
            e = (r.get(P["email"]) or "").lower()
            r["email_deliverability"] = ev[e]["status"] if e in ev else ""
        with open(f, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            for r in rows:
                w.writerow({k: r.get(k, "") for k in fields})
    from collections import Counter
    allrows = [r for _, rows in table for r in rows]
    print(json.dumps(Counter(r["verify_status"] for r in allrows)), file=sys.stderr)


if __name__ == "__main__":
    main()
