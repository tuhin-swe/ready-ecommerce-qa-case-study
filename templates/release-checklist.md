# Release readiness checklist

What I run through before a build goes live. Each line is a yes/no; a "no"
either gets fixed or gets written down as a known issue the client agreed to.

## Automated
- [ ] Full backend suite green on the release commit (not "green on my branch")
- [ ] Mobile app unit/widget tests green for every app that changed
- [ ] New behaviour has at least one test that would fail without the fix
- [ ] Access-control meta test passes: no route without an access rule

## Data and deploy
- [ ] New migrations run on a copy of production-like data; they are insert-only or reversible
- [ ] One-off backfill commands listed in the release note, in order
- [ ] Scheduled jobs (cron) needed by the release are listed
- [ ] Frontend assets rebuilt; app builds bumped where the API contract changed

## Manual, on the real build
- [ ] Core flows end to end per role: customer orders → seller accepts → rider delivers → payout
- [ ] Every changed screen at 390 px (phone), 768 px (tablet), 1440 px (desktop)
- [ ] Every changed screen in every supported language (long words, right number formats)
- [ ] Web panel and mobile app offer the same features for the same role
- [ ] Permission spot check: a restricted staff account cannot open what it was not given

## Communication
- [ ] Each client requirement marked in the tracker as "already existed" or "fixed", with how-to-test steps
- [ ] Release note: what changed, what to run, what the client must configure
