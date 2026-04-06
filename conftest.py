"""
conftest.py  (root)
-------------------
Root-level pytest configuration.
Registers the --browser CLI option and provides the shared WebDriver fixtures
used by all Selenium tests.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


# ---------------------------------------------------------------------------
# CLI option
# ---------------------------------------------------------------------------

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="Browser to run Selenium tests against (default: chrome)",
    )


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture
def driver(browser):
    """Yield a WebDriver instance for Chrome or Firefox, then quit."""
    drv = _create_driver(browser)
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


@pytest.fixture
def driver_firefox():
    """Explicit Firefox fixture for cross-browser tests."""
    drv = _create_driver("firefox")
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _create_driver(browser: str):
    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--headless")
        return webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options,
        )
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options,
    )
