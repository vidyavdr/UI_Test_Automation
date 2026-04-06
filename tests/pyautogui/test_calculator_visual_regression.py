"""
tests/pyautogui/test_calculator_visual_regression.py
-----------------------------------------------------
Visual regression tests for the Windows Standard Calculator.
Captures screenshots after known operations and compares against baselines.

First run: baselines are created automatically.
Subsequent runs: diff ratio must not exceed the configured threshold.

Prerequisites:
- Windows OS with Calculator (calc.exe) available
- Pillow installed (pip install Pillow)
"""

import subprocess
import time

import pytest
import pyautogui

from utils.screenshot_helper import pyautogui_screenshot
from utils.visual_comparator import compare_to_baseline, save_baseline

pytestmark = [pytest.mark.pyautogui, pytest.mark.regression]

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.15

VISUAL_THRESHOLD = 0.03  # 3 % pixel diff tolerance


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(autouse=True)
def open_calculator():
    proc = subprocess.Popen(["calc.exe"])
    time.sleep(1.5)
    yield
    proc.terminate()
    time.sleep(0.3)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _press(*keys: str) -> None:
    for key in keys:
        pyautogui.press(key)
        time.sleep(0.1)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestCalculatorVisualRegression:

    def test_initial_state_matches_baseline(self):
        """Fresh Calculator with nothing typed should match baseline."""
        pyautogui.press("escape")
        time.sleep(0.3)
        shot = pyautogui_screenshot("calc_initial_state")
        assert shot, "Screenshot capture failed"
        passed, diff = compare_to_baseline(shot, "calc_initial_state", VISUAL_THRESHOLD)
        assert passed, f"Visual regression failed: diff={diff:.4f} > threshold={VISUAL_THRESHOLD}"

    def test_result_display_after_addition(self):
        """2 + 2 = 4 — display state should be stable."""
        pyautogui.press("escape")
        _press("2", "+", "2", "=")
        shot = pyautogui_screenshot("calc_2_plus_2")
        assert shot
        passed, diff = compare_to_baseline(shot, "calc_2_plus_2", VISUAL_THRESHOLD)
        assert passed, f"Visual regression failed for 2+2: diff={diff:.4f}"

    def test_result_display_after_multiplication(self):
        pyautogui.press("escape")
        _press("6", "*", "7", "=")
        shot = pyautogui_screenshot("calc_6_times_7")
        assert shot
        passed, diff = compare_to_baseline(shot, "calc_6_times_7", VISUAL_THRESHOLD)
        assert passed, f"Visual regression failed for 6*7: diff={diff:.4f}"

    def test_clear_returns_to_zero_state(self):
        pyautogui.press("escape")
        _press("9", "9", "9")
        pyautogui.press("escape")  # Clear
        time.sleep(0.2)
        shot = pyautogui_screenshot("calc_after_clear")
        assert shot
        passed, diff = compare_to_baseline(shot, "calc_after_clear", VISUAL_THRESHOLD)
        assert passed, f"Visual regression failed after clear: diff={diff:.4f}"
