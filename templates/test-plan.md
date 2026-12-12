# Test plan template (one feature)

**Feature:** e.g. "Shop owners can give their staff access to individual pages"

## 1. Risks first
What would hurt most if it broke? Rank them, test in that order.
1. A user gets access they should not have (data leak, money)
2. A user loses access they need (blocks work)
3. The UI lies: shows a page or button that then fails

## 2. Model
- **Actors:** admin, shop owner (3 shop types), staff with 0 / some / all permissions, guest
- **Objects:** every route in the shop panel
- **Rule:** staff open a route only if granted; owners only inside their own shop; shop type limits which routes exist at all

## 3. Tests by layer
| Layer | What | How |
|---|---|---|
| Meta | every route has an access rule; every offered permission exists | one test walks the router |
| API / feature | role × route matrix; IDOR (swap ids); escalation (send forbidden fields) | parametrized tests |
| UI | menu shows only granted pages; 390 px layout | Playwright + screenshots |
| Manual | a real staff account, real shop data, both languages | exploratory session, 30 min |

## 4. Exit criteria
- All High risks covered by automated tests
- Full suite green on the release commit
- Exploratory session notes attached, bugs logged
