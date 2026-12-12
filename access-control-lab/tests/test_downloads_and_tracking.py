"""
Things that leak quietly: invoice links with customer details, exports
without a login, and live location of a person.
"""
import time

from lab.app import sign
from tests.conftest import ADMIN, OWNER_A, OWNER_B, RIDER

INVOICE = "/preorders/7001/invoice"


def test_invoice_is_not_public(as_user):
    assert as_user(None).get(INVOICE).status_code == 404


def test_invoice_opens_for_its_shop_and_admin(as_user):
    assert as_user(OWNER_A).get(INVOICE).status_code == 200
    assert as_user(ADMIN).get(INVOICE).status_code == 200
    assert as_user(OWNER_B).get(INVOICE).status_code == 404


def test_signed_link_opens_without_login(client):
    # the mobile app gets a signed link, so it still works from the app
    assert client.get(sign(INVOICE)).status_code == 200


def test_tampered_signature_is_refused(client):
    assert client.get(sign(INVOICE)[:-1] + "0").status_code == 404


def test_signed_link_for_one_invoice_does_not_open_another(client):
    link = sign(INVOICE).replace("/7001/", "/7002/")
    assert client.get(link).status_code == 404


def test_expired_link_is_refused(client):
    assert client.get(sign(INVOICE, ttl=60, now=time.time() - 3600)).status_code == 404


def test_report_export_is_scoped_to_own_shop(as_user):
    assert as_user(OWNER_A).get("/reports/export").get_json()["scope"] == 100
    assert as_user(ADMIN).get("/reports/export").get_json()["scope"] == "all"


def test_rider_location_only_during_own_delivery(as_user, app):
    path = f"/riders/{RIDER}/location"
    assert as_user(None).get(path).status_code == 401
    assert as_user(OWNER_B).get(path).status_code == 404     # not their order
    assert as_user(OWNER_A).get(path).status_code == 200     # delivering their order
    assert as_user(ADMIN).get(path).status_code == 200

    app.config["DELIVERIES"][0].delivered = True
    assert as_user(OWNER_A).get(path).status_code == 404     # gone after delivery
