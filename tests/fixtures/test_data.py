"""
tests/fixtures/test_data.py
---------------------------
Centralised test data for the entire suite.
Import constants from here rather than hardcoding values in test files.
"""

# ---------------------------------------------------------------------------
# Login form (https://the-internet.herokuapp.com/login)
# ---------------------------------------------------------------------------

VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"

# Pairs of (username, password) that should all produce an error
INVALID_CREDENTIALS = [
    ("", ""),
    ("tomsmith", "wrongpassword"),
    ("notauser", VALID_PASSWORD),
    (" ", VALID_PASSWORD),
]

# Legacy alias kept for backward compat with test_login_form.py
INVALID_EMAILS = INVALID_CREDENTIALS

# ---------------------------------------------------------------------------
# Registration form
# ---------------------------------------------------------------------------

VALID_REGISTRATION = {
    "first_name": "Jane",
    "last_name": "Doe",
    "email": "jane.doe+test@example.com",
    "password": "Str0ng!Pass",
}

INVALID_EMAILS_REGISTRATION = [
    "notanemail",
    "missing@domain",
    "@nodomain.com",
    "",
]

# ---------------------------------------------------------------------------
# Calculator (PyAutoGUI)
# ---------------------------------------------------------------------------

# Each entry: (list_of_key_presses, expected_display_result_as_string)
CALCULATOR_OPERATIONS = [
    (["2", "+", "2", "="], "4"),
    (["9", "-", "3", "="], "6"),
    (["6", "*", "7", "="], "42"),
    (["8", "/", "2", "="], "4"),
    (["1", "0", "+", "5", "="], "15"),
    (["0", ".", "5", "+", "0", ".", "5", "="], "1"),
]

# ---------------------------------------------------------------------------
# Navigation flows
# ---------------------------------------------------------------------------

NAV_MENU_ITEMS = [
    ("Dropdown", "/dropdown"),
    ("Checkboxes", "/checkboxes"),
    ("Drag and Drop", "/drag_and_drop"),
    ("Frames", "/frames"),
]

BASE_URL = "https://the-internet.herokuapp.com"
