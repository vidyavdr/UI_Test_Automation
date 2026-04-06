"""
pages/navigation_page.py
------------------------
Page Object for navigation / multi-step flow testing.
Targets https://the-internet.herokuapp.com
"""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class NavigationPage(BasePage):
    _HOME_LINKS = (By.CSS_SELECTOR, "ul li a")

    def open(self) -> "NavigationPage":  # type: ignore[override]
        super().open("/")
        return self

    def get_all_nav_links(self) -> list[tuple[str, str]]:
        """Return list of (text, href) tuples for every link on the homepage."""
        links = self.driver.find_elements(*self._HOME_LINKS)
        return [(a.text.strip(), a.get_attribute("href") or "") for a in links]

    def navigate_to(self, href_fragment: str) -> "NavigationPage":
        self.driver.get(f"https://the-internet.herokuapp.com{href_fragment}")
        return self

    def page_heading(self) -> str:
        try:
            return self.find(By.TAG_NAME, "h3").text
        except Exception:
            try:
                return self.find(By.TAG_NAME, "h1").text
            except Exception:
                return ""
