# usa-first-check-angels

USA-wide angel investors (individuals, based anywhere in the US except the San Francisco Bay Area) who are listed as pre-seed angels. Private repo. 800 people from AngelMatch (parts 01-08) plus 444 from NFX Signal (parts 09-17, 19, 21, 23, 25), plus 18 from published angel lists (part 18), plus 44 from angel group leadership rosters (parts 20, 22, 24). No outreach has been sent to anyone on this list.

Bay Area people are excluded on purpose: they belong to `bay-area-first-check-angels`. This list is also deduped by LinkedIn slug and exact name against `angel-investors`, `early-investors-bay-area`, `early-investors-europe`, `early-investors-asia`, `lead-round-investors`, `funded-founders-orion` and `funded-founders-katmai`.

## Files
`usa_first_check_angels_2026-12-03_partNN.csv` (parts 01-08, AngelMatch source) and `usa_first_check_angels_2026-12-04_partNN.csv` (parts 09-17, NFX Signal source; 100 rows each for 09-10, 71 for 11, 12 for 12, 18 for 13, 13 for 14, 18 for 15, 16 for 16, 14 for 17; 22 for 21, 17 for 23, 7 for 25), `MANIFEST.md` (sources, drops, counts).

## Columns
| column | meaning |
|---|---|
| rank | row number in this list |
| name, city, state | from the AngelMatch public listing, city/state as listed there |
| tier | `A_core_angel_headline`: LinkedIn headline/profile text itself says angel / investor / venture / scout / syndicate etc, and the LinkedIn location matches the listed state or city. `B_broader_us_angel`: weaker evidence (see match basis). Treat B as lower confidence |
| linkedin_url | LinkedIn profile found by searching name + city + state + angel investor |
| linkedin_match_basis | what was matched: name always; location and investor keyword where noted |
| linkedin_headline_location_text | the profile text the match was judged on |
| angel_source_profile | the AngelMatch public profile the person came from |
| source_claims | what the source says about the person (Angel/Individual, stage Pre-Seed). This is the source's claim, not independently verified |
| angel_types_listed, stages_listed, sectors_listed, portfolio_companies_listed, portfolio_count_listed, listing_location | copied from the person's AngelMatch profile (up to 10 sectors and 15 portfolio companies). Source-listed, not independently verified; useful for outreach personalization. Blank for 18 rows where the profile belonged to a different same-name person |
| email, email_tier, email_source_url | `email_verified_own_site`: address read from a page on the same domain as the address (own site or fund page). `email_third_party_unverified`: address printed on a third-party page that names the person (directory, article, podcast page), source URL given, NOT confirmed as current or personal. Blank with `none_published_found` otherwise. No guessed or pattern emails; people-search sites (ContactOut etc) are not used |
| phone, phone_tier | only genuinely published numbers. Direct cells are almost never public, so this is blank with `none_published_found` unless a source is cited |
| notes | free text |

## Honest limits
- "First-check angel" rests on the AngelMatch classification (Angel/Individual plus Pre-Seed stage) and the LinkedIn text. It is not a confirmation that each person will answer or write a first check.
- LinkedIn identity is matched by name, location and headline from a search result, not by a person confirming it. Tier B rows are the least certain.
- Most angels do not publish an email or phone. Blank is the honest value.



## Parts 09-11 (NFX Signal, Dec 4)
Source is each person's public signal.nfx.com profile page (URL in `angel_source_profile`). LinkedIn URL, roles, check size, location and sector tags come from that profile, so the LinkedIn match is the one Signal lists, not a search guess. Tiers: `A_core_angel_signal` = Angel role plus an investor keyword in the Signal headline; `B_broader_us_angel` = other Angel/Scout/Solo roles. Stages and portfolio are blank (Signal does not list them in this view). Emails were enriched afterward from web search results: 108 of 271 rows have an email (30 `email_verified_own_site`, 78 `email_third_party_unverified` with the source URL; people-search sites excluded, no pattern guesses, ambiguous cases dropped). The other 163 stay `none_published_found`. Phones are blank. Check size is source-listed, not verified.

## Part 12 (NFX Signal shared parts 002-003, Dec 4)
Same standard as parts 09-11, sourced from the shared `nfx_shared/profiles_part002.jsonl` + `profiles_part003.jsonl` dumps (960 profiles) in `angel-investors`. 188 angel-tagged; drops: 105 no US-state location, 29 Bay Area, 9 no LinkedIn, 18 duplicate LinkedIn slug, 15 duplicate name (against this repo plus the 7 shared dedupe lists and the funded-founders repos). Net new: 12 rows (9 tier A, 3 tier B), ranks 1072-1083. Emails: 7 of 12 found published (2 `email_verified_own_site`, 5 `email_third_party_unverified` with source URL; people-search/data-broker sources excluded, no pattern guesses, conflicting addresses dropped or noted as alt). 1 published phone (press-release contact, labeled). Repo total: 1,083 rows.

## Part 13 (NFX Signal shared part 004, Dec 4)
Same standard as parts 09-12, from `nfx_shared/profiles_part004.jsonl` (480 profiles). 98 angel-tagged; drops: 47 no US-state location, 11 Bay Area, 10 no LinkedIn, 10 duplicate LinkedIn slug, 1 duplicate name (against this repo plus the 7 shared dedupe lists and the funded-founders repos), 1 additional Bay Area drop (Stanford, CA). Net new: 18 rows (12 tier A, 6 tier B), ranks 1084-1101. Emails: 9 of 18 published (3 `email_verified_own_site`, 6 `email_third_party_unverified` with source URL; people-search/data-broker/directory sources excluded, no pattern guesses, conflicts dropped or noted as alt). Phones: none published. Repo total: 1,101 rows.

## Part 14 (NFX Signal shared parts 005-006, Dec 4)
Same standard, from `nfx_shared/profiles_part005.jsonl` + `part006` (960 profiles). Part 005 yielded zero net-new rows (120 angel-tagged, all dropped: 61 no US-state location, 24 Bay Area, 6 no LinkedIn, 1 malformed LinkedIn, 11 duplicate slug, 17 duplicate name). Part 006: 92 angel-tagged; drops: 47 no US-state location, 16 Bay Area + 1 on review (South San Francisco), 3 no LinkedIn, 9 duplicate slug, 3 duplicate name. Net new: 13 rows (11 tier A, 2 tier B), ranks 1102-1114. Emails: 7 of 13 published (1 `email_verified_own_site`, 6 `email_third_party_unverified` with source URL). Phones: none published. Repo total: 1,114 rows.

## Part 15 (NFX Signal shared part 007, Dec 4)
Same standard, from `nfx_shared/profiles_part007.jsonl` (480 profiles). 88 angel-tagged; drops: 50 no US-state location, 12 Bay Area, 3 no LinkedIn, 5 duplicate slug, 0 duplicate name. Net new: 18 rows (14 tier A, 4 tier B), ranks 1115-1132. Emails: 7 of 18 published (1 `email_verified_own_site`, 6 `email_third_party_unverified` with source URL). Phones: none published. Repo total: 1,132 rows.

## Part 16 (NFX Signal shared part 008, Dec 4)
Same standard, from `nfx_shared/profiles_part008.jsonl` (480 profiles). 94 angel-tagged; drops: 49 no US-state location, 17 Bay Area, 3 no/bad LinkedIn, 9 duplicate slug, 0 duplicate name. Net new: 16 rows (13 tier A, 3 tier B), ranks 1133-1148. Emails: 3 of 16 published (1 `email_verified_own_site`, 2 `email_third_party_unverified` with source URL). Phones: none published. Repo total: 1,148 rows.

## Part 17 (NFX Signal shared part 009, Dec 4)
Same standard, from `nfx_shared/profiles_part009.jsonl` (480 profiles). 73 angel-tagged; drops: 34 no US-state location, 17 Bay Area, 4 no LinkedIn, 4 duplicate slug, 0 duplicate name. Net new: 14 rows (11 tier A, 3 tier B), ranks 1149-1162. Emails: 4 of 14 published (1 `email_verified_own_site`, 3 `email_third_party_unverified` with source URL). Phones: none published. Repo total: 1,162 rows.

## Part 18 (published angel lists, Dec 4)
First non-Signal batch under the widened-source directive. Sources: turbofund.io published angel lists for New York and Los Angeles (50 named angels). Drops: 12 no LinkedIn link on source page, 19 duplicate slug/name vs repo parts 01-17 and nfx_shared/dedupe lists, 1 funded-founders-orion overlap (Assaf Rappaport). Net new: 18 rows (all tier A; explicitly angel-listed by source), ranks 1163-1180. LinkedIn basis: link printed on the source list. Emails: 7 of 18 published (1 `email_verified_own_site`, 6 `email_third_party_unverified` with source URL). Phones: none published. Repo total: 1,180 rows.

## Part 19 (NFX Signal shared part 010, Dec 4)
Same standard, from `nfx_shared/profiles_part010.jsonl` (480 profiles). 141 angel-tagged; drops: 73 no US-state location, 33 Bay Area, 9 no/bad LinkedIn, 10 duplicate slug/name. Net new: 16 rows (11 tier A, 5 tier B), ranks 1181-1196. Emails: 5 of 16 published (2 `email_verified_own_site`, 3 `email_third_party_unverified` with source URL). Phones: 1 published (Kinsella, press-release contact line naming him). Repo total: 1,196 rows.

## Part 20 (angel group leadership rosters, Dec 4)
Second widened-source batch. Sources: Houston Angel Network leadership roster (18 named with LinkedIn links) and Launchpad Venture Group team page (14 named with LinkedIn links; 3 operations staff excluded as non-investors). Drops: 9 duplicate slug vs repo parts 01-19 and nfx_shared/dedupe lists (most of Launchpad already in sibling repos), 0 funded-founders overlap. Net new: 19 rows (all tier A; angel-group leadership), ranks 1197-1215. LinkedIn basis: link printed on the roster page. Emails: 8 of 19 published (4 `email_verified_own_site`, 4 `email_third_party_unverified`). Phones: 4 published with per-person naming. Repo total: 1,215 rows.

## Part 21 (NFX Signal shared part012, Dec 5)
480 raw profiles, 121 angel-tagged. Drops: 359 not angel, 16 no LinkedIn, 57 no US-state location, 19 Bay Area, 5 duplicate slug, 2 duplicate name. Net new: 22 rows, ranks 1216-1237 (13 tier A, 9 tier B). Fresh sibling dedupe and funded-founders overlap checks completed; 0 funded-founders hits across 25 Orion and 39 Katmai root CSV files. Part011 previously yielded 0 net-new after refreshed sibling dedupe. Emails: 5 published, all email_third_party_unverified under the domain-based tier definition; no phone retained. Flucas via FundraisingFox, Curran via Mindmaps, Giugno via PRNewswire, Weinstein via his Argus Innovation site with matching LinkedIn slug, Hiremath via his own site (Cloudflare-encoded Gmail). Personal Gmail addresses on a different site domain stay third-party tier under the schema. Ben Broad's LinkedIn search excerpt showed an address but source-page retrieval failed, so omitted. All Signal source pages re-read at 8+ second spacing; Prativa Joshi's newer Highmark Ventures headline replaces older shared-dump text. Check ranges may describe affiliated funds, not personal angel checks. Source-listed locations can be stale; Omer Bese's newer personal resume lists Los Angeles, not Signal's New York, noted in row. Repo total: 1,237 rows.

## Part 22 (Alliance of Angels and Chicago Booth rosters, Dec 5)
10 net-new rows, ranks 1238-1247, all tier A by explicit angel-group leadership. Sources: https://www.allianceofangels.com/leadership and https://boothangelschicago.com/team/. LinkedIn links are printed on source rosters. Locations grounded separately in named biographies/directories, cited in row notes; metro-area locations preserved as such. Bill Roule omitted because treasurer role alone did not establish personal investing; Borislava Karageorgieva held back pending more specific location evidence. Staff omitted; duplicated roster identities removed. Booth page incorrectly reuses Anjoo Rai-Marchant's LinkedIn link on Cindy Machles and intern cards, so those mismatched links were not used. 2 published emails, both third-party unverified, no phones. Dan Rosen excluded by exact-name dedupe against funded-founders Orion, regardless of possible namesake identity. Buehling address is historical, flagged. Gary Ritner's directory contact omitted because contact page did not name him beside the address. Fresh sibling dedupe and current funded-founders root CSV overlap checks completed before push. Repo total: 1,247 rows.

## Part 23 (NFX shared part013, Dec 5)
480 raw profiles: initial drops 352 not angel, 2 no LinkedIn, 78 no US-state location, 16 Bay Area, 11 duplicate slug. 21 provisional survivors. Review drops: Jonathan Bush exact-name overlap in funded-founders; Stephen Garden newer LinkedIn lists San Francisco; Angus Davis newer LinkedIn lists Puerto Rico (outside state/DC scope); Scott Cunningham role/firm mismatch (paralegal/call-center manager at GRA) held as insufficient investing evidence. Final: 17 rows, ranks 1248-1264, 12 tier A and 5 tier B. 3 published third-party unverified emails (Bialecki, Islam, Franceschetti), no personal phones. Brittany Brody website address rejected for uncertain identity; newer LinkedIn location differs, row flagged. Alex Zubillaga funded-founders substring mention inspected and not an exact-name record overlap. Funded-founders root pass: 27 Orion + 46 Katmai CSVs, all responses validated. Signal pages read with 8+ second spacing. Source-listed check ranges may be fund rather than personal angel checks. Repo total: 1,264 rows.

## Part 24 (Golden Seeds chapter chairs, Dec 5)
15 rows, ranks 1265-1279. Official roster: https://www.goldenseeds.com/chapters-reach. LinkedIn identity and location grounded in name + Golden Seeds + location search results, not guessed URLs; direct LinkedIn fetches did not return content. Metro-area locations preserved. Linda Singh is listed in Minneapolis, not assumed Chicago from chapter role. Rachel Stuve held because initial search did not return an identified LinkedIn profile. All tier A by explicit angel-network leadership, not independent proof of personal first-check activity. One published email: Loretta McCarthy, historical 2017 Angel Capital Association-hosted press release, third-party unverified, with alternate Redbud address noted. No personal phones. Other masked broker addresses and generic group contacts excluded. Fresh sibling and current funded-founder CSV overlap checks completed before commit. Repo total: 1,279 rows.

## Part 25 (NFX Signal shared part014, Dec 5)
Same standard, from `nfx_shared/profiles_part014.jsonl` (480 raw profiles). 79 angel-tagged; drops: 401 not angel, 4 no LinkedIn, 44 no US-state location, 15 Bay Area, 9 duplicate slug, 0 duplicate name. Net new: 7 rows (5 tier A, 2 tier B - Sam Nazarian "Chairman and CEO at sbe Lifestyle Hospitality" and Ian Borthwick "Founder at Leveraged Media": angel listed but no investor keyword in headline), ranks 1280-1286. Funded-founders overlap re-check: 0 hits across 28 Orion and 47 Katmai root CSVs. Emails: 0 of 7 published; generic firm contacts (diamandis.com info@/press@/assistant, sbe hello@, Burnt Island connect@, Venture Forum Operations@) excluded as non-personal. Phones: none published. Signal pages read with 8+ second spacing. Repo total: 1,286 rows.
