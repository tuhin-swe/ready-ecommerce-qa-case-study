"""
IDOR and privilege escalation: change an id or a field in the request and
see whether the server still trusts it.
"""
from tests.conftest import ADMIN, OWNER_A, OWNER_B, STAFF_A_ORDERS, STAFF_B


def test_owner_sees_own_staff(as_user):
    assert as_user(OWNER_A).get(f"/shop/employees/{STAFF_A_ORDERS}").status_code == 200


def test_owner_cannot_open_another_shops_staff(as_user):
    # 404 (not 403) so the response does not confirm the user exists
    assert as_user(OWNER_A).get(f"/shop/employees/{STAFF_B}").status_code == 404


def test_owner_cannot_delete_another_shops_staff(as_user, app):
    assert as_user(OWNER_A).delete(f"/shop/employees/{STAFF_B}").status_code == 404
    assert STAFF_B in app.config["USERS"]


def test_owner_cannot_touch_admin_or_other_owner(as_user):
    for target in (ADMIN, OWNER_B, OWNER_A):
        assert as_user(OWNER_A).delete(f"/shop/employees/{target}").status_code == 404


def test_new_employee_cannot_be_given_admin_role(as_user):
    r = as_user(OWNER_A).post("/shop/employees", json={"role": "admin"})
    assert r.status_code == 422


def test_only_shop_permissions_can_be_granted(as_user):
    r = as_user(OWNER_A).post("/shop/employees", json={
        "role": "staff",
        "permissions": ["shop.order.index", "admin.settings.edit", "admin.users.destroy"],
    })
    assert r.status_code == 201
    assert r.get_json()["permissions"] == ["shop.order.index"]


def test_staff_without_employee_permission_cannot_manage_staff(as_user):
    assert as_user(STAFF_A_ORDERS).post("/shop/employees", json={"role": "staff"}).status_code == 403
