"""
A tiny multi-vendor marketplace API, written only to demonstrate how I test
access control. Everything here is invented: users, shops, routes, data.

Roles
  admin  - platform admin, sees everything
  owner  - owns one shop, can do everything inside that shop
  staff  - works for one shop, can do only what the owner granted
  rider  - delivers orders
  guest  - not signed in

Sign-in is faked with an `X-User` header so the tests stay readable.
"""
from __future__ import annotations

import hashlib
import hmac
import time
from dataclasses import dataclass, field
from functools import wraps

from flask import Flask, abort, g, jsonify, request

SECRET = b"demo-only-secret"


@dataclass
class User:
    id: int
    role: str                      # admin | owner | staff | rider
    shop_id: int | None = None
    permissions: set[str] = field(default_factory=set)


@dataclass
class Delivery:
    order_id: int
    shop_id: int
    rider_id: int
    delivered: bool = False


# --- seed data (reset for every test by create_app) -------------------------
def seed():
    users = {
        1: User(1, "admin"),
        10: User(10, "owner", shop_id=100),
        11: User(11, "staff", shop_id=100, permissions={"shop.order.index"}),
        12: User(12, "staff", shop_id=100, permissions={"shop.order.index", "shop.pos.checkout"}),
        20: User(20, "owner", shop_id=200),
        21: User(21, "staff", shop_id=200),
        30: User(30, "rider", shop_id=None),
    }
    deliveries = [Delivery(order_id=5001, shop_id=100, rider_id=30)]
    preorders = {7001: {"shop_id": 100, "customer": "Jane Doe", "total": 49.0}}
    return users, deliveries, preorders


SHOP_ROLES = {"staff"}             # roles a shop owner may hand out

# Every route must appear here or in PUBLIC_ROUTES. A test enforces this, so a
# new route cannot ship without someone deciding who may open it.
ROUTE_PERMISSIONS: dict[str, str] = {
    "shop_orders": "shop.order.index",
    "shop_pos_checkout": "shop.pos.checkout",
    "shop_employee_show": "shop.employee.index",
    "shop_employee_delete": "shop.employee.destroy",
    "shop_employee_create": "shop.employee.create",
    "report_export": "auth",           # any signed-in user, scoped to own data
    "preorder_invoice": "owner-or-signed",
    "rider_location": "admin-or-active-delivery",
}
PUBLIC_ROUTES = {"static", "health", "dashboard_page"}


def sign(path: str, ttl: int = 3600, now: float | None = None) -> str:
    expires = int((now or time.time()) + ttl)
    sig = hmac.new(SECRET, f"{path}|{expires}".encode(), hashlib.sha256).hexdigest()
    return f"{path}?expires={expires}&signature={sig}"


def has_valid_signature() -> bool:
    expires = request.args.get("expires", type=int)
    sig = request.args.get("signature", "")
    if not expires or expires < time.time():
        return False
    good = hmac.new(SECRET, f"{request.path}|{expires}".encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(good, sig)


def create_app() -> Flask:
    app = Flask(__name__)
    users, deliveries, preorders = seed()
    app.config.update(USERS=users, DELIVERIES=deliveries, PREORDERS=preorders)

    @app.before_request
    def load_user():
        uid = request.headers.get("X-User", type=int)
        g.user = users.get(uid) if uid else None

    def login_required(view):
        @wraps(view)
        def wrapper(*a, **kw):
            if g.user is None:
                abort(401)
            return view(*a, **kw)
        return wrapper

    def shop_permission(view):
        """Owner: everything in own shop. Staff: only granted permissions."""
        @wraps(view)
        def wrapper(*a, **kw):
            u = g.user
            if u is None:
                abort(401)
            if u.role == "admin":
                return view(*a, **kw)
            if u.role not in ("owner", "staff") or u.shop_id is None:
                abort(403)
            if u.role == "staff" and ROUTE_PERMISSIONS[view.__name__] not in u.permissions:
                abort(403)
            return view(*a, **kw)
        return wrapper

    def own_employee(user_id: int) -> User:
        """404, not 403: do not even confirm that another shop's user exists."""
        target = users.get(user_id)
        me = g.user
        if (target is None or target.role != "staff" or target.shop_id != me.shop_id
                or target.id == me.id):
            abort(404)
        return target

    # --- public -------------------------------------------------------------
    @app.get("/health")
    def health():
        return {"ok": True}

    @app.get("/dashboard")
    def dashboard_page():
        return DASHBOARD_HTML

    # --- shop panel ---------------------------------------------------------
    @app.get("/shop/orders")
    @shop_permission
    def shop_orders():
        return {"shop_id": g.user.shop_id, "orders": []}

    @app.post("/shop/pos/checkout")
    @shop_permission
    def shop_pos_checkout():
        return {"placed": True}, 201

    @app.get("/shop/employees/<int:user_id>")
    @shop_permission
    def shop_employee_show(user_id):
        return {"id": own_employee(user_id).id}

    @app.delete("/shop/employees/<int:user_id>")
    @shop_permission
    def shop_employee_delete(user_id):
        users.pop(own_employee(user_id).id)
        return "", 204

    @app.post("/shop/employees")
    @shop_permission
    def shop_employee_create():
        body = request.get_json(force=True)
        if body.get("role") not in SHOP_ROLES:
            return {"error": "Please choose one of the roles in the list."}, 422
        # only permissions the shop itself may grant
        allowed = {p for p in body.get("permissions", []) if p.startswith("shop.")}
        new = User(max(users) + 1, "staff", shop_id=g.user.shop_id, permissions=allowed)
        users[new.id] = new
        return {"id": new.id, "permissions": sorted(new.permissions)}, 201

    # --- downloads ----------------------------------------------------------
    @app.get("/reports/export")
    @login_required
    def report_export():
        scope = "all" if g.user.role == "admin" else g.user.shop_id
        return {"scope": scope, "rows": []}

    @app.get("/preorders/<int:preorder_id>/invoice")
    def preorder_invoice(preorder_id):
        po = preorders.get(preorder_id) or abort(404)
        u = g.user
        allowed = has_valid_signature() or (
            u is not None and (u.role == "admin" or u.shop_id == po["shop_id"]))
        if not allowed:
            abort(404)
        return po

    # --- live tracking ------------------------------------------------------
    @app.get("/riders/<int:rider_id>/location")
    @login_required
    def rider_location(rider_id):
        u = g.user
        ok = u.role == "admin" or any(
            d.rider_id == rider_id and d.shop_id == u.shop_id and not d.delivered
            for d in deliveries)
        if not ok:
            abort(404)
        return {"rider_id": rider_id, "lat": 0.0, "lng": 0.0}

    return app


DASHBOARD_HTML = """<!doctype html><html><head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
 body{font-family:system-ui;margin:0}
 .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;padding:16px}
 .card{border:1px solid #ddd;border-radius:12px;padding:16px}
 table{width:100%;border-collapse:collapse} .scroll{overflow-x:auto;padding:16px}
</style></head><body>
<h1 style="padding:0 16px">Shop dashboard</h1>
<div class="cards"><div class="card">New orders <b>0</b></div><div class="card">Preparing <b>1</b></div>
<div class="card">On the way <b>1</b></div><div class="card">Today <b>0</b></div></div>
<div class="scroll"><table><tr><th>Order</th><th>Customer</th><th>Status</th><th>Total</th><th>Rider</th></tr>
<tr><td>#5001</td><td>Jane Doe</td><td>On the way</td><td>49.00</td><td>R-30</td></tr></table></div>
</body></html>"""
