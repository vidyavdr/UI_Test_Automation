"""
tests/selenium/test_registration_form.py
----------------------------------------
Functional tests for a registration / practice form.
Target: https://demoqa.com/automation-practice-form

Covers:
- Successful form submission with valid data
- Email field validation for invalid formats (parametrised)
- Required field enforcement
"""

import pytest

from pages.registration_page import RegistrationPage
from tests.fixtures.test_data import (
    VALID_REGISTRATION,
    INVALID_EMAILS_REGISTRATION,
)

pytestmark = [pytest.mark.selenium, pytest.mark.regression]


class TestRegistrationSuccess:

    @pytest.mark.smoke
    def test_valid_submission_shows_success_modal(self, driver):
        page = RegistrationPage(driver).open()
        page.fill_name(
            VALID_REGISTRATION["first_name"],
            VALID_REGISTRATION["last_name"],
        )
        page.fill_email(VALID_REGISTRATION["email"])
        page.submit()
        assert page.is_success_modal_visible(), (
            "Expected success modal after valid form submission"
        )

    def test_page_title_is_correct(self, driver):
        RegistrationPage(driver).open()
        assert "DEMOQA" in driver.title or "demoqa" in driver.current_url

    def test_form_url_is_correct(self, driver):
        RegistrationPage(driver).open()
        assert "automation-practice-form" in driver.current_url


class TestRegistrationValidation:

    @pytest.mark.parametrize("bad_email", INVALID_EMAILS_REGISTRATION)
    def test_invalid_email_does_not_submit(self, driver, bad_email):
        page = RegistrationPage(driver).open()
        page.fill_name(
            VALID_REGISTRATION["first_name"],
            VALID_REGISTRATION["last_name"],
        )
        page.fill_email(bad_email)
        page.submit()
        assert not page.is_success_modal_visible(), (
            f"Form should NOT succeed with bad email: '{bad_email}'"
        )

    def test_empty_first_name_blocks_submission(self, driver):
        page = RegistrationPage(driver).open()
        page.fill_name("", VALID_REGISTRATION["last_name"])
        page.fill_email(VALID_REGISTRATION["email"])
        page.submit()
        assert not page.is_success_modal_visible()

    def test_empty_last_name_blocks_submission(self, driver):
        page = RegistrationPage(driver).open()
        page.fill_name(VALID_REGISTRATION["first_name"], "")
        page.fill_email(VALID_REGISTRATION["email"])
        page.submit()
        assert not page.is_success_modal_visible()
