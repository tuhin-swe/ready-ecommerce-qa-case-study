# Case study 3: Getting a six-surface platform ready for launch

*Marketplace: admin panel, storefront, seller web panel, and customer / seller / rider mobile apps (Flutter) · two-week release-readiness phase · details anonymized*

## Context
A client sent requirement lists almost every day, each touching several
surfaces at once: "sellers should be able to X" means the web seller panel,
the seller app, the API between them, and often the admin side too.

## How I worked
- **One tracker row per requirement**, filed under the surface it belongs to. Every reply to the client said either *"already existed"* or *"fixed"*, **always with steps to test it themselves**. That kept the back-and-forth short.
- **Parity rule:** every feature in a mobile app must also exist in its web panel. I checked both sides for each change.
- **Real devices and emulators** for the apps, with dedicated QA accounts per shop type (restaurant, retail, grocery, fashion, services), so each test started from known data.
- **Automate the regression, explore the new.** Each fix got a test; each new screen got a manual pass on phone width and in both languages.

## Numbers (from the two weeks)
| | |
|---|---|
| Fixes and features shipped (commits) | 60+ in the backend/web repo, 70 across the three apps |
| Automated test files I wrote | 67 backend feature-test files, 23 Flutter test files |
| Backend suite on release day | 2,000+ tests, run in full before the release |
| Surfaces covered | 6 |

## Things that bit, and what I changed
- **A shared test database** meant that a long suite run and manual testing interfered: test cleanup swept rows I was using by hand. Rule: no manual data changes while the suite runs.
- **A "demo mode" guard** blocked writes in the local environment, so write-path tests passed for the wrong reason (nothing happened). Tests now run with the production setting and assert on the effect, not only the status code.
- **Writing the user manual found 8 bugs.** Describing each screen step by step for an end user exposed settings that had no effect and texts that were never translated. Writing docs is now part of my QA pass.

## Outcome
The platform was released with every client requirement either verified or
explicitly agreed as a known item, plus a written deploy checklist
(migrations, backfills, scheduler, asset build, app builds).
See [release-checklist](../templates/release-checklist.md).
