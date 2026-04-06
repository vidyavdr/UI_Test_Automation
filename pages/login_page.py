"""
pages/login_page.py
-------------------
Page Object for https://the-internet.herokuapp.com/login
"""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    # Locators
    _PATH = "/login"
    _USERNAME = (By.ID, "username")
    _PASSWORD = (By.ID, "password")
    _SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    _FLASH = (By.ID, "flash")
    _LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")

    def open(self) -> "LoginPage":  # type: ignore[override]
        super().open(self._PATH)
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        self.type_text(*self._USERNAME, username)
        self.type_text(*self._PASSWORD, password)
        self.click(*self._SUBMIT)
        return self

    def is_logged_in(self) -> bool:
        return self.is_present(*self._LOGOUT)

    def is_error_displayed(self) -> bool:
        try:
            flash = self.find_visible(*self._FLASH)
            return "error" in flash.get_attribute("class")
        except Exception:
            return False

    def flash_message(self) -> str:
        try:
            return self.find_visible(*self._FLASH).text
        except Exception:
            return ""

    def username_field_value(self) -> str:
        try:
            return self.find(*self._USERNAME).get_attribute("value") or ""
        except Exception:
            return ""
