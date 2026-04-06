"""
pages/registration_page.py
--------------------------
Page Object for a generic registration form.
Targets https://demoqa.com/automation-practice-form as the practice endpoint.
"""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

BASE = "https://demoqa.com"


class RegistrationPage(BasePage):
    _PATH = "/automation-practice-form"

    _FIRST_NAME = (By.ID, "firstName")
    _LAST_NAME = (By.ID, "lastName")
    _EMAIL = (By.ID, "userEmail")
    _SUBMIT = (By.ID, "submit")
    _SUCCESS_MODAL = (By.ID, "example-modal-sizes-title-lg")

    def open(self) -> "RegistrationPage":  # type: ignore[override]
        self.driver.get(f"{BASE}{self._PATH}")
        return self

    def fill_name(self, first: str, last: str) -> "RegistrationPage":
        self.type_text(*self._FIRST_NAME, first)
        self.type_text(*self._LAST_NAME, last)
        return self

    def fill_email(self, email: str) -> "RegistrationPage":
        self.type_text(*self._EMAIL, email)
        return self

    def submit(self) -> "RegistrationPage":
        self.driver.execute_script(
            "arguments[0].click();",
            self.find_clickable(*self._SUBMIT),
        )
        return self

    def is_success_modal_visible(self) -> bool:
        try:
            return self.find_visible(*self._SUCCESS_MODAL).is_displayed()
        except Exception:
            return False

    def is_email_field_invalid(self) -> bool:
        try:
            el = self.find(*self._EMAIL)
            return el.get_attribute("class") is not None and "field-error" in (
                el.get_attribute("class") or ""
            )
        except Exception:
            return False
