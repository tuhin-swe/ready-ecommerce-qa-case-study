"""
Every screen must work on a phone. The check that catches most layout bugs:
nothing may be wider than the viewport, at phone, tablet and desktop widths.
Screenshots go to artifacts/ so a human can look too.
"""
import threading
from pathlib import Path

import pytest

playwright = pytest.importorskip("playwright.sync_api")
from werkzeug.serving import make_server  # noqa: E402

from lab.app import create_app  # noqa: E402

pytestmark = pytest.mark.e2e
VIEWPORTS = {"phone": (390, 844), "tablet": (768, 1024), "desktop": (1440, 900)}
ARTIFACTS = Path(__file__).resolve().parents[2] / "artifacts"


@pytest.fixture(scope="module")
def base_url():
    server = make_server("127.0.0.1", 0, create_app())
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(scope="module")
def browser():
    with playwright.sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.mark.parametrize("name", VIEWPORTS)
def test_dashboard_has_no_horizontal_overflow(browser, base_url, name):
    w, h = VIEWPORTS[name]
    page = browser.new_page(viewport={"width": w, "height": h})
    page.goto(f"{base_url}/dashboard")

    too_wide = page.evaluate("""() => [...document.querySelectorAll('body *')]
        .filter(el => !el.closest('.scroll'))          // tables may scroll inside their box
        .filter(el => el.getBoundingClientRect().right > innerWidth + 1)
        .map(el => el.tagName + '.' + el.className)""")

    ARTIFACTS.mkdir(exist_ok=True)
    page.screenshot(path=ARTIFACTS / f"dashboard-{name}.png", full_page=True)
    assert page.evaluate("document.documentElement.scrollWidth") <= w
    assert too_wide == []
