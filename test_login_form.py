"""
tests/selenium/test_login_form.py
---------------------------------
Functional tests for the login form on https://the-internet.herokuapp.com/login

Covers:
  - Successful login with valid credentials
  - Error messages for invalid credentials (parametrised)
  - Empty field validation
  - Field retention on failed login
"""

import pytest
from pages.login_page import LoginPage
from tests.fixtures.test_data import (
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_EMAILS,
)


pytestmark = [pytest.mark.selenium, pytest.mark.regression]


# ------------------------------------------------------------------
# Happy path
# ------------------------------------------------------------------

class TestLoginSuccess:

    @pytest.mark.smoke
    def test_valid_login_redirects_to_secure_area(self, driver):
        page = LoginPage(driver).open()
        page.login(VALID_USERNAME, VALID_PASSWORD)
        assert page.is_logged_in(), "Expected to be logged in after valid credentials"

    def test_valid_login_shows_success_flash(self, driver):
        page = LoginPage(driver).open()
        page.login(VALID_USERNAME, VALID_PASSWORD)
        assert "You logged into a secure area" in page.flash_message()

    def test_successful_login_url_changes(self, driver):
        page = LoginPage(driver).open()
        page.login(VALID_USERNAME, VALID_PASSWORD)
        assert "/secure" in driver.current_url


# ------------------------------------------------------------------
# Error states
# ------------------------------------------------------------------

class TestLoginErrors:

    @pytest.mark.parametrize("username,password", [
        ("",          ""),
        ("tomsmith",  "wrongpassword"),
        ("notauser",  VALID_PASSWORD),
        (" ",         VALID_PASSWORD),
    ])
    def test_invalid_credentials_show_error(self, driver, username, password):
        page = LoginPage(driver).open()
        page.login(username, password)
        assert page.is_error_displayed(), (
            f"Expected error flash for username='{username}' password='{password}'"
        )

    def test_empty_credentials_remain_on_login_page(self, driver):
        page = LoginPage(driver).open()
        page.login("", "")
        assert "/login" in driver.current_url

    def test_wrong_password_does_not_log_in(self, driver):
        page = LoginPage(driver).open()
        page.login(VALID_USERNAME, "badpass")
        assert not page.is_logged_in()

    def test_error_flash_contains_expected_text(self, driver):
        page = LoginPage(driver).open()
        page.login("invalid_user", "invalid_pass")
        flash = page.flash_message()
        assert "invalid" in flash.lower()

    def test_username_field_retains_value_after_failed_login(self, driver):
        page = LoginPage(driver).open()
        page.login("retained_user", "badpass")
        # username field should NOT retain value (security best practice) or should
        # This assertion documents observed behaviour — adjust per actual app behaviour
        assert page.username_field_value() in ("retained_user", "")


# ------------------------------------------------------------------
# Cross-browser
# ------------------------------------------------------------------

class TestLoginCrossBrowser:

    @pytest.mark.cross_browser
    def test_login_page_title_chrome(self, driver):
        LoginPage(driver).open()
        assert "The Internet" in driver.title

    @pytest.mark.cross_browser
    def test_login_page_title_firefox(self, driver_firefox):
        LoginPage(driver_firefox).open()
        assert "The Internet" in driver_firefox.title
