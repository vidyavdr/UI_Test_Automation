"""
utils/driver_factory.py
-----------------------
Centralised WebDriver factory.
Keeps driver creation logic in one place; conftest.py delegates here.
"""

from __future__ import annotations

import logging

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

logger = logging.getLogger(__name__)


def create_driver(browser: str = "chrome", headless: bool = True):
    """
    Return a configured WebDriver instance.

    Args:
        browser: "chrome" or "firefox"
        headless: Run without a visible window when True (default).

    Returns:
        selenium.webdriver.Remote instance
    """
    browser = browser.lower()
    logger.info("Creating %s driver (headless=%s)", browser, headless)

    if browser == "firefox":
        return _make_firefox(headless)
    return _make_chrome(headless)


def _make_chrome(headless: bool):
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options,
    )


def _make_firefox(headless: bool):
    options = webdriver.FirefoxOptions()
    if headless:
        options.add_argument("--headless")
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    return webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install()),
        options=options,
    )
