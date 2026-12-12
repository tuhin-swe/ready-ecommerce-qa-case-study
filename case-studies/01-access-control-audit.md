# Case study 1: A permission feature that turned into a security audit

*Multi-vendor marketplace · backend (PHP/Laravel) · details anonymized*

## Context
The client asked for a small feature: shop owners should be able to give their
own staff access to more pages (orders, bookings, reviews, payouts...). On
paper that is a list of checkboxes.

## What I did
Before adding checkboxes I asked: *who can reach this code today, and how?*
I mapped every route of the shop panel against the roles that could call it,
then attacked the edges: changed ids in URLs, sent fields the form does not
show, called endpoints without signing in.

## What I found (5 issues beyond the request)

| # | Issue | Class | Severity |
|---|---|---|---|
| 1 | The staff management page acted on **any user id**: a shop owner could delete, reset the password of, or grant permissions to users of other shops, including platform admins | IDOR / broken object-level authorization | High |
| 2 | A shop owner could create a new employee with the **platform admin role** | Privilege escalation | High |
| 3 | Every staff member could place point-of-sale orders, whatever they were granted | Broken function-level authorization | Medium |
| 4 | Pre-order invoices **with customer details**, report exports and analytics answered **without a login** | Missing authentication / data exposure | High |
| 5 | Any signed-in user could read **any delivery rider's live location** | Excessive data exposure (personal data) | High |

## How they were fixed
- Every employee action first checks the target belongs to the caller's shop, and answers **404, not 403**, so the response does not confirm that someone else's user exists.
- Roles and permissions a shop may hand out come from an allowlist on the server. Whatever the form sends is intersected with it.
- POS actions follow the POS permission instead of a "everyone may" shortcut.
- Downloads need a login. Links the mobile apps open are **signed and expire**, so apps keep working without a session cookie.
- Rider location: admin, or the shop whose order that rider is delivering *right now*; access ends at delivery.

## How it stays fixed
10 new automated tests, including one that walks the router and fails the
build if **any route has no access rule**. Then a full-suite run (2,000+
tests) and a live check with a restricted staff account at phone and desktop
widths.

The [access-control-lab](../access-control-lab) in this repo shows the same test
techniques on an invented app you can run.

## What I took away
A feature request about permissions is a free invitation to audit them.
The bugs were not in the new checkboxes. They were in old pages everyone assumed were fine.
