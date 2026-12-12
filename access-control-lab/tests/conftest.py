import pytest

from lab.app import create_app

ADMIN, OWNER_A, STAFF_A_ORDERS, STAFF_A_POS, OWNER_B, STAFF_B, RIDER = 1, 10, 11, 12, 20, 21, 30


@pytest.fixture
def app():
    return create_app()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def as_user(client):
    """as_user(uid).get('/path') -> request signed in as that user."""
    class _As:
        def __init__(self, uid):
            self.h = {"X-User": str(uid)} if uid else {}

        def __getattr__(self, method):
            fn = getattr(client, method)
            return lambda path, **kw: fn(path, headers={**self.h, **kw.pop("headers", {})}, **kw)

    return _As
