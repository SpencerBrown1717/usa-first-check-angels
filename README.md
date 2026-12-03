# usa-first-check-angels

USA-wide angel investors (individuals, based anywhere in the US except the San Francisco Bay Area) who are listed as pre-seed angels. Private repo. Target 800 people. No outreach has been sent to anyone on this list.

Bay Area people are excluded on purpose: they belong to `bay-area-first-check-angels`. This list is also deduped by LinkedIn slug and exact name against `angel-investors`, `early-investors-bay-area`, `early-investors-europe`, `early-investors-asia`, `lead-round-investors`, `funded-founders-orion` and `funded-founders-katmai`.

## Files
`usa_first_check_angels_2026-12-03_partNN.csv` (100 rows each), `MANIFEST.md` (sources, drops, counts).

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
