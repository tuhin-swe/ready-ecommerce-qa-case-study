# Case study 2: Tests that check the configuration, not just the code

*Role-based access control with ~200 permissions · details anonymized*

## Problem
Permissions lived in config files: a list of `group.action` names, aliases
("this sub-route follows that page's permission"), and per-module additions.
Every new route needed a matching entry. Nobody noticed when one was missing,
because a missing entry fails **closed**: the page silently became impossible
to grant. Staff could not be given dozens of pages, and nobody knew why.

## Approach: meta tests
Instead of writing one test per page, I wrote tests about the *whole set*:

1. **Every route can be granted.** Walk the router; each shop route must map to an offered permission directly or through an alias. Allowed exceptions are listed by name (logout, dashboard).
2. **Every offered permission exists** in the database after migrations, so a checkbox never saves into nothing.
3. **Every alias points to a real permission.** A typo in an alias would otherwise grant nothing, or the wrong thing.
4. **Each shop type is offered only its own pages.** A restaurant is not offered retail pages, and the reverse.

## Result
- The first run listed ~55 unmapped sub-routes, which became the to-do list for the fix.
- New routes now fail CI until someone decides who may open them. The decision is forced at review time, not discovered in production.
- A data migration (insert-only, safe to re-run) adds the missing permissions on deploy.

## Why I like this pattern
A per-page test proves one page works. A meta test proves **the next page
someone adds** will not be forgotten. It costs one test and keeps paying.

Runnable version of the idea: `test_every_route_has_an_owner_decision` in
[access-control-lab](../access-control-lab/tests/test_permission_matrix.py).
