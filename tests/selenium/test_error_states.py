"""
tests/selenium/test_error_states.py
------------------------------------
Tests for error states, inline error messages, disabled states,
and toast/flash notifications across the-internet.herokuapp.com

Covers:
- Login error flash messages
- 404 / not-found page behaviour
- Disabled input detection
- Alert and JS dialog handling
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from tests.fixtures.test_data import BASE_URL

pytestmark = [pytest.mark.selenium, pytest.mark.regression]


class TestFlashMessages:

    def test_login_error_flash_is_visible(self, driver):
        page = LoginPage(driver).open()
        page.login("wrong", "wrong")
        assert page.is_error_displayed(), "Error flash should appear on bad login"

    def test_login_error_flash_text_mentions_invalid(self, driver):
        page = LoginPage(driver).open()
        page.login("bad_user", "bad_pass")
        flash = page.flash_message()
        assert "invalid" in flash.lower(), (
            f"Flash message '{flash}' should mention 'invalid'"
        )

    def test_successful_login_shows_success_flash(self, driver):
        page = LoginPage(driver).open()
        page.login("tomsmith", "SuperSecretPassword!")
        flash = page.flash_message()
        assert "logged into" in flash.lower()


class TestDisabledElements:

    def test_disabled_input_demo(self, driver):
        """
        Verify disabled input field is not interactable.
        Uses https://the-internet.herokuapp.com/dynamic_controls as the target.
        """
        driver.get(f"{BASE_URL}/dynamic_controls")
        wait = WebDriverWait(driver, 10)

        # The text input starts disabled
        text_input = driver.find_element(By.CSS_SELECTOR, "input[type='text']")
        assert not text_input.is_enabled(), "Input should start disabled"

    def test_enable_button_makes_input_active(self, driver):
        driver.get(f"{BASE_URL}/dynamic_controls")
        wait = WebDriverWait(driver, 15)

        enable_btn = driver.find_element(By.CSS_SELECTOR, "form#input-example button")
        enable_btn.click()

        # Wait for the input to become enabled
        text_input = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='text']"))
        )
        assert text_input.is_enabled(), "Input should be enabled after clicking Enable"


class TestJavaScriptAlerts:

    def test_js_alert_is_accepted(self, driver):
        driver.get(f"{BASE_URL}/javascript_alerts")
        driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
        alert = driver.switch_to.alert
        alert_text = alert.text
        alert.accept()
        result = driver.find_element(By.ID, "result").text
        assert "You successfuly clicked an alert" in result

    def test_js_confirm_accept(self, driver):
        driver.get(f"{BASE_URL}/javascript_alerts")
        driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
        driver.switch_to.alert.accept()
        result = driver.find_element(By.ID, "result").text
        assert "Ok" in result

    def test_js_confirm_dismiss(self, driver):
        driver.get(f"{BASE_URL}/javascript_alerts")
        driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
        driver.switch_to.alert.dismiss()
        result = driver.find_element(By.ID, "result").text
        assert "Cancel" in result


class TestNotFoundPage:

    def test_nonexistent_path_returns_404_or_error(self, driver):
        driver.get(f"{BASE_URL}/this-page-does-not-exist-xyz")
        # Either a 404 page is shown or title changes — check both
        is_error = (
            "404" in driver.title
            or "not found" in driver.page_source.lower()
            or driver.current_url != f"{BASE_URL}/this-page-does-not-exist-xyz"
        )
        assert is_error, "Expected an error indicator for a nonexistent URL"
