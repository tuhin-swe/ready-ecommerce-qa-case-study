# access-control-lab

An invented multi-vendor marketplace API (Flask) and the tests I would write
for its access control. It is small on purpose: the point is the tests.

## The app
| Role | May do |
|---|---|
| admin | everything |
| owner | everything inside their own shop |
| staff | only what their shop owner granted |
| rider | deliver orders |
| guest | public pages only |

Sign-in is faked with an `X-User: <id>` header.

## The tests
| File | Technique |
|---|---|
| [test_permission_matrix.py](tests/test_permission_matrix.py) | Role × endpoint table in one parametrized test, plus a **meta test**: every route must have an access rule |
| [test_idor_and_escalation.py](tests/test_idor_and_escalation.py) | Swap ids across tenants (expect 404, not 403); try to grant the admin role or admin permissions |
| [test_downloads_and_tracking.py](tests/test_downloads_and_tracking.py) | Signed, expiring links (tampered, wrong id, expired); exports scoped to own shop; live location only during the shop's own delivery |
| [e2e/test_responsive.py](tests/e2e/test_responsive.py) | Playwright: nothing wider than the viewport at 390 / 768 / 1440 px; screenshots to `artifacts/` |

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium   # only for the e2e tests
pytest                 # everything (30 tests)
pytest -m "not e2e"    # API tests only, no browser needed
```

## Try breaking it
The tests earn their keep when the code is wrong. Remove the `own_employee()`
check in `lab/app.py`, or add a route without listing it in
`ROUTE_PERMISSIONS`, and watch which tests fail and how clearly they say why.
