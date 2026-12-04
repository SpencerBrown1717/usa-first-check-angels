# MANIFEST (Dec 3 2026)

Source pool: AngelMatch public investor listings (angelmatch.io/investors/by-stage/pre-seed/<state>), ~4,255 pre-seed rows nationwide, filtered to type Angel/Individual, country US, city outside the SF Bay Area: 2,112 candidates; 1,937 with a usable full name and city.
LinkedIn: one search per candidate (name + city + state + angel investor), result accepted only if the profile title contains first and last name.

Drops (counts):
- no LinkedIn match found: 128
- LinkedIn profile outside US: 24
- LinkedIn location is Bay Area: 19 (belongs to the Bay Area list)
- already delivered in other repos by LinkedIn slug: 37
- already delivered in other repos by exact name: 11
- duplicate within this list: 3
- not yet deduped against `bay-area-first-check-angels` (no files pushed there yet at build time); Bay Area residents are excluded by location instead. Recheck before each push.

Result: 800 rows = 663 tier A + 137 tier B. Email enrichment pass (one web search per row, address must appear on a page that names the person and its local part must contain the first or last name): 62 email_verified_own_site, 270 email_third_party_unverified, 61 candidates dropped because the only source was a people-search site (ContactOut, InstantCheckmate etc). 468 rows have no email. Phones: 0 published found.


Enrichment pass 2 (Dec 3): per-row AngelMatch profile fetch for sectors, stages, portfolio companies. 18 rows had a profile location that did not match the row (same-name collision): enrichment withheld and tier set to B. Bay Area repo re-checked: 0 overlap.


Email enrichment pass 3 (Dec 3, 3:20 PM): per-person web search for their own site / fund team page, then direct fetch of those pages (+/contact, /about). Accepted only if the page names the person and the address local part contains their first or last name. Result: 384 of 800 rows have an email (91 email_verified_own_site, 293 email_third_party_unverified, labeled with source URL), 416 none found. 25 rows show a different second address in notes as alt_email_seen (not substituted). Phones: still 0 published found. warm_intro_* columns preserved as pulled from the repo at 3:23 PM.


Email QA repair pass 4 (Dec 4, 3:50 AM): re-checked the five rows flagged in QA where a cited page did not print the address. Brunson rbrunson@centurionag.com downgraded to email_third_party_unverified (printed in a Georgia Manufacturing Alliance roundtable PDF). Fialkow DFialkow@generalcatalyst.com and Green kyle.green@handleglobal.com removed (no public page found printing them) -> none_published_found. David C. david@expatwealthmanagementservices.com downgraded to email_third_party_unverified (printed on the firm's contact page, which names the owner David Clark; identity match to the one-letter-surname LinkedIn profile is uncertain). Wrigley desiree.vw@p33chicago.com kept as email_third_party_unverified, source corrected to Private Equity International's Velocity Catalyst Management profile, which prints it. New totals: 382 of 800 rows have an email (87 email_verified_own_site, 295 email_third_party_unverified), 418 none found. Phones: still 0 published found.

NFX Signal batch (Dec 4, parts 09-11): search-index grid (1,590 queries restricted to signal.nfx.com, no site crawling) plus the shared nfx_shared part001 dump gave 598 angel/scout candidates. After name dedupe against all 7 investor repos (nfx_shared/dedupe): 397; 350 after dropping Bay Area headers. Profile pages fetched at the 8s crawl-delay (339 fetched, 10 unparsable). Drops: 29 no US-state office location, 24 no Angel/Scout/Solo role, 8 no LinkedIn, 6 duplicate LinkedIn slug, 1 malformed LinkedIn URL (Adele Weaver, not a profile path). Net new: 271 rows (189 tier A, 82 tier B), ranks 801-1071. Overlap re-check against all 7 dedupe lists: 0. Emails and phones not yet enriched.

NFX email enrichment (Dec 4, parts 09-11): 108 of 271 rows got a published email (30 email_verified_own_site, 78 email_third_party_unverified with source URL). Sources were web search results; people-search sites excluded, no pattern guesses, ambiguous or conflicting addresses dropped. 163 rows stay none_published_found.

NFX shared parts 002-003 batch (Dec 4, part 12): 960 profiles in nfx_shared/profiles_part002.jsonl + profiles_part003.jsonl; 188 angel-tagged. Drops: 105 no US-state office location, 29 Bay Area location, 9 no LinkedIn URL, 18 duplicate LinkedIn slug vs this repo + 7 shared dedupe lists, 15 duplicate exact name vs the same sets. Net new: 12 rows (9 tier A, 3 tier B), ranks 1072-1083. Tier B reasons: headline without investor keyword (Rogers, Chu), identity uncertainty (Grant). Overlap re-check against all dedupe lists and the two funded-founders repos: 0. Email enrichment: 7 of 12 rows have a published email (2 email_verified_own_site, 5 email_third_party_unverified with source URL); each accepted address was re-read on its cited page; people-search/data-broker sources excluded, no pattern guesses, conflicting addresses dropped or noted as alt_email_seen. 5 rows stay none_published_found. Phones: 1 published (Regina Gwynn, press-release contact, labeled phone_published_press_release). Repo total: 1,083 rows.

NFX shared part 004 batch (Dec 4, part 13): 480 profiles in nfx_shared/profiles_part004.jsonl; 98 angel-tagged. Drops: 47 no US-state office location, 11 Bay Area location, 10 no LinkedIn URL, 10 duplicate LinkedIn slug, 1 duplicate exact name (vs this repo + 7 shared dedupe lists), plus 1 Bay Area drop on review (Stanford, CA). Net new: 18 rows (12 tier A, 6 tier B), ranks 1084-1101. Overlap re-check against the two funded-founders repos: 0. Email enrichment: 9 of 18 rows have a published email (3 email_verified_own_site, 6 email_third_party_unverified with source URL); each accepted address was re-read on its cited page; people-search/data-broker/directory-only sources excluded (Donald Fischer dropped: only a directory page, firm mismatch), no pattern guesses, conflicts dropped or noted as alt_email_seen. 9 rows stay none_published_found. Phones: none published. Repo total: 1,101 rows.
