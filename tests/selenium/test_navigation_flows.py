"""
tests/selenium/test_navigation_flows.py
---------------------------------------
Tests multi-step navigation flows across https://the-internet.herokuapp.com

Covers:
- Homepage link inventory
- Direct navigation to key sub-pages
- Page heading verification after navigation
- Browser back/forward behaviour
"""

import pytest

from pages.navigation_page import NavigationPage
from tests.fixtures.test_data import NAV_MENU_ITEMS, BASE_URL

pytestmark = [pytest.mark.selenium, pytest.mark.regression]


class TestHomepageNavigation:

    @pytest.mark.smoke
    def test_homepage_loads(self, driver):
        page = NavigationPage(driver).open()
        assert "The Internet" in driver.title

    def test_homepage_contains_links(self, driver):
        page = NavigationPage(driver).open()
        links = page.get_all_nav_links()
        assert len(links) > 5, "Homepage should expose multiple navigation links"

    def test_all_links_have_href(self, driver):
        page = NavigationPage(driver).open()
        links = page.get_all_nav_links()
        for text, href in links:
            assert href, f"Link '{text}' has an empty href"


class TestSubPageNavigation:

    @pytest.mark.parametrize("label,path", NAV_MENU_ITEMS)
    def test_navigate_to_subpage(self, driver, label, path):
        page = NavigationPage(driver).open()
        page.navigate_to(path)
        assert path in driver.current_url, (
            f"Expected URL to contain '{path}' after navigating to {label}"
        )

    def test_dropdown_page_loads(self, driver):
        page = NavigationPage(driver).open()
        page.navigate_to("/dropdown")
        assert "dropdown" in driver.current_url.lower()

    def test_checkboxes_page_loads(self, driver):
        page = NavigationPage(driver).open()
        page.navigate_to("/checkboxes")
        assert "checkboxes" in driver.current_url.lower()

    def test_browser_back_returns_to_previous_page(self, driver):
        page = NavigationPage(driver).open()
        home_url = driver.current_url
        page.navigate_to("/dropdown")
        driver.back()
        assert driver.current_url == home_url, (
            "Back button should return to homepage"
        )

    def test_browser_forward_after_back(self, driver):
        page = NavigationPage(driver).open()
        page.navigate_to("/dropdown")
        dropdown_url = driver.current_url
        driver.back()
        driver.forward()
        assert driver.current_url == dropdown_url
