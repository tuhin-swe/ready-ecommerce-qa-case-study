"""
One table, every role x every endpoint. Reading the table is the review:
a wrong cell is a bug in the product or in the table, and both are worth
a conversation.
"""
import pytest

from lab.app import PUBLIC_ROUTES, ROUTE_PERMISSIONS, create_app
from tests.conftest import ADMIN, OWNER_A, RIDER, STAFF_A_ORDERS, STAFF_A_POS

GUEST = None

MATRIX = [
    # who,            method, path,                  expected
    (GUEST,           "get",  "/shop/orders",        401),
    (RIDER,           "get",  "/shop/orders",        403),
    (STAFF_A_ORDERS,  "get",  "/shop/orders",        200),
    (OWNER_A,         "get",  "/shop/orders",        200),
    (ADMIN,           "get",  "/shop/orders",        200),
    # POS needs its own permission: seeing orders is not enough
    (STAFF_A_ORDERS,  "post", "/shop/pos/checkout",  403),
    (STAFF_A_POS,     "post", "/shop/pos/checkout",  201),
    (OWNER_A,         "post", "/shop/pos/checkout",  201),
    # downloads
    (GUEST,           "get",  "/reports/export",     401),
    (STAFF_A_ORDERS,  "get",  "/reports/export",     200),
]


@pytest.mark.parametrize("who,method,path,expected", MATRIX,
                         ids=[f"{w}-{m}-{p}" for w, m, p, _ in MATRIX])
def test_matrix(as_user, who, method, path, expected):
    assert getattr(as_user(who), method)(path).status_code == expected


def test_every_route_has_an_owner_decision():
    """Fails the build when a new route ships without an access rule."""
    endpoints = {r.endpoint for r in create_app().url_map.iter_rules()}
    undecided = endpoints - set(ROUTE_PERMISSIONS) - PUBLIC_ROUTES
    assert not undecided, f"routes with no access rule: {sorted(undecided)}"


def test_no_stale_rules():
    endpoints = {r.endpoint for r in create_app().url_map.iter_rules()}
    assert set(ROUTE_PERMISSIONS) <= endpoints
