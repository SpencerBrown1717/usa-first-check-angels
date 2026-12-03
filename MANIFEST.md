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
