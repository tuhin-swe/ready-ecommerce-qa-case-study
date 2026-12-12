# Bug report template

The template I use for every defect. A developer should be able to reproduce
it without asking me anything.

| Field | What goes in it |
|---|---|
| **ID / Date** | `BUG-0142` · 2026-12-10 |
| **Area** | Admin panel · Storefront · Seller panel · Customer app · Seller app · Rider app · API |
| **Title** | What is wrong, in one line. Not "page broken" but "Staff can delete users of another shop". |
| **Environment** | Build / commit, device or browser, viewport, language, account type |
| **Steps** | Numbered, starting from a known state (which account, which data) |
| **Expected** | What should happen, and where that rule comes from (spec, client message, common sense) |
| **Actual** | What happens. Screenshot / screen recording / HTTP response |
| **Priority** | High: data leak, money, blocks a core flow · Medium: wrong but has a workaround · Low: cosmetic |
| **Status** | Open → Fixed → Verified (by me, on the build that ships) |
| **Fix / root cause** | Filled in after the fix, in plain words |
| **Regression test** | Name of the automated test that now guards it |

## Example (from the lab, invented data)

**Title:** Shop owner can delete another shop's staff by changing the id in the URL
**Steps:** 1. Sign in as owner of Shop A. 2. `DELETE /shop/employees/21` (staff of Shop B).
**Expected:** 404. The user is not theirs, and the response should not confirm the user exists.
**Actual:** 204. The user is deleted.
**Priority:** High (IDOR, data loss across tenants)
**Regression test:** `test_owner_cannot_delete_another_shops_staff`
