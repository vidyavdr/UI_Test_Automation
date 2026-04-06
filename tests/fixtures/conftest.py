"""
tests/fixtures/conftest.py
--------------------------
Shared fixtures scoped to the test suite (not root-level driver setup).
"""

import pytest


@pytest.fixture(autouse=True)
def reset_implicit_wait(driver):
    """Reset implicit wait to default after each test (defensive)."""
    yield
    try:
        driver.implicitly_wait(5)
    except Exception:
        pass  # driver may already be closed
