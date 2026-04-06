"""
pages/base_page.py
------------------
Base class for all Page Object Model (POM) pages.
Provides shared helpers: navigation, waits, and screenshot capture.
"""

from __future__ import annotations

import logging
from typing import Optional

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from utils.screenshot_helper import selenium_screenshot

logger = logging.getLogger(__name__)

BASE_URL = "https://the-internet.herokuapp.com"
DEFAULT_TIMEOUT = 10


class BasePage:
    """All page objects inherit from this class."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def open(self, path: str = "") -> "BasePage":
        url = f"{BASE_URL}{path}"
        logger.info("Navigating to %s", url)
        self.driver.get(url)
        return self

    # ------------------------------------------------------------------
    # Element helpers
    # ------------------------------------------------------------------

    def find(self, by: str, value: str) -> WebElement:
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def find_clickable(self, by: str, value: str) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable((by, value)))

    def find_visible(self, by: str, value: str) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    def is_present(self, by: str, value: str) -> bool:
        try:
            self.driver.find_element(by, value)
            return True
        except Exception:
            return False

    # ------------------------------------------------------------------
    # Interactions
    # ------------------------------------------------------------------

    def click(self, by: str, value: str) -> None:
        self.find_clickable(by, value).click()

    def type_text(self, by: str, value: str, text: str) -> None:
        element = self.find(by, value)
        element.clear()
        element.send_keys(text)

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    def screenshot(self, name: str) -> Optional[str]:
        return selenium_screenshot(self.driver, name)

    @property
    def title(self) -> str:
        return self.driver.title

    @property
    def current_url(self) -> str:
        return self.driver.current_url
