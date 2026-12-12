# Hi, I'm Arifur Rahman Tuhin · QA Engineer → SDET

I test products the way an attacker, a busy shop owner, and a customer on a
cheap phone would use them, and then I write the code that keeps them working.

Most recently I was the QA engineer, working as an SDET, on a **multi-vendor
marketplace** with six surfaces: admin panel, storefront, seller web panel,
and customer, seller and rider mobile apps. I took it through release
readiness: I found bugs, fixed many of them myself, and guarded each fix with
automated tests.

> Client and employer code stays private. This repo holds **anonymized case
> studies** of that work and a **runnable lab** I wrote from scratch to show
> the same techniques. All names, data and code in it are invented.

---

## Impact at a glance

| | |
|---|---|
| 🔐 **5 access-control vulnerabilities** found and fixed in one audit | IDOR, privilege escalation, missing auth on data exports, live-location exposure |
| 🧪 **90 automated test files** written | 67 backend feature-test files (PHPUnit) + 23 Flutter test files |
| ✅ **2,000+ test backend suite** | run in full before the release |
| 🚀 **130 commits in two weeks** | across 4 repositories (backend/web + 3 mobile apps) |
| 📱 **6 surfaces · 2 languages · 3 screen widths** | every change checked at 390 / 768 / 1440 px, in English and Bangla |

---

## Case studies

| | What it shows |
|---|---|
| [**1. A permission feature that turned into a security audit**](case-studies/01-access-control-audit.md) | Security testing, OWASP API Top 10 thinking, fixing + regression tests |
| [**2. Tests that check the configuration, not just the code**](case-studies/02-tests-that-test-the-config.md) | Meta tests that make CI catch the *next* forgotten route |
| [**3. Getting a six-surface platform ready for launch**](case-studies/03-multi-platform-release.md) | Release QA, requirement tracking, web ↔ mobile parity |
| [**4. Second-language and phone-width testing**](case-studies/04-localization-and-responsive.md) | i18n bugs, responsive checks, visual artifacts in CI |

## Runnable lab: [`access-control-lab/`](access-control-lab)

A small invented marketplace API with **30 tests** (pytest + Playwright),
covering the patterns from the case studies:

- a **role × endpoint permission matrix** as one readable table
- a **meta test** that fails CI when a route ships without an access rule
- **IDOR and privilege-escalation** tests (swap ids, send forbidden fields)
- **signed, expiring download links** (valid, tampered, wrong id, expired)
- **personal-data exposure**: rider location only during the shop's own delivery
- **responsive e2e**: no element wider than the viewport at 3 widths, with screenshots uploaded as CI artifacts

```bash
cd access-control-lab
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && python -m playwright install chromium
pytest            # 30 passed
```

## Toolbox

| Area | Tools I use |
|---|---|
| Backend testing | PHPUnit / Laravel feature tests, pytest, API testing (Postman, HTTP-level tests) |
| UI & e2e | Playwright (Python), browser DevTools, screenshot review at fixed viewports |
| Mobile | Flutter widget / unit tests, Android emulator + adb, real-device checks |
| Security | Access-control & IDOR testing, auth on downloads, signed URLs, OWASP API Top 10 |
| CI / workflow | GitHub Actions, Git, test artifacts, release checklists |
| Languages | PHP, Python, Dart, JavaScript, SQL |
| Process | Risk-based test plans, bug reports a developer can act on, requirement trackers with how-to-test steps |

## How I work

1. **Risk first.** What hurts most if it breaks: data leaks, money, blocked core flows. Test that first.
2. **Every fix gets a test** that fails without it.
3. **Test the edges people don't click:** other ids, hidden fields, no login, expired links, phone width, the second language.
4. **Report so nobody has to ask.** Every reply says *"already existed"* or *"fixed"*, with steps to check.

Templates I use: [bug report](templates/bug-report.md) ·
[test plan](templates/test-plan.md) · [release checklist](templates/release-checklist.md)

---

📫 Open to SDET / QA automation roles · [arifur.swe@gmail.com](mailto:arifur.swe@gmail.com) · GitHub [@tuhin-swe](https://github.com/tuhin-swe)
