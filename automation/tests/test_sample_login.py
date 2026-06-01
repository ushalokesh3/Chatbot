import pytest
from automation.pages.login_page import LoginPage


@pytest.mark.integration
def test_sample_login(page, base_url):
    lp = LoginPage(page, base_url)
    lp.goto('/')
    # Example: attempt a login flow — replace with real selectors and data
    try:
        lp.login('user@example.com', 'password123')
    except Exception:
        page.screenshot(path='failure.png')
        raise
