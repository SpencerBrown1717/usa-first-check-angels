# Verification (verify/)

`verify_people.py` re-checks every person in the list against public pages. It never guesses emails and never sends email.

Run it from the repo root after new daily rows land:

```
python3 verify/verify_people.py --repo . --profile usa_fc
```

Only rows not already in `verify/usa_fc_verification.csv` are fetched, so a daily rerun checks just the new rows. `--recheck` redoes everything; `--recheck-status listed_only` redoes one status.

## Columns added to each list CSV
| column | meaning |
|---|---|
| verify_status | `verified`: name found today on the person's own site (the row's email_source_url), the row's LinkedIn is linked from it, and the email is printed on it. `listed_only`: name found only on the AngelMatch profile, so identity rests on the directory and the LinkedIn match is by name and location. `unverifiable`: page unreachable, name not on it, or the row's LinkedIn or verified email is not on the person's own page |
| verify_detail | what was checked and what was found, including whether the email is printed on its source page and whether its domain has MX records |
| verify_source_url | the page the check used |
| verified_at | date of the check |
| email_deliverability | ZeroBounce result for the address (paid, about 2 cents per email; blank if not run) |

## Dec 4, 2026 run (800 people)
- verified: 39
- listed_only: 722 (AngelMatch only; 63 of these AngelMatch pages link the row's LinkedIn)
- unverifiable: 39. 38 are named on their own site with their email, but the LinkedIn on the row is not linked there, so the LinkedIn may be a different person.
- corrected: 0.
- emails: 384 on the list. Of 91 marked verified own site, 82 are printed on that page today and 9 are not. Of 293 marked third party, 178 are printed on their source page today and 115 are not. 16 addresses are on domains with no mail server. No ZeroBounce run yet.
