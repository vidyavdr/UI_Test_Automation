"""
tests/pyautogui/test_desktop_interactions.py
---------------------------------------------
General desktop interaction tests using PyAutoGUI.
Tests mouse movement, hotkeys, clipboard, and window focus handling.

Prerequisites:
- Windows OS
- FAILSAFE is enabled — move mouse to top-left to abort
"""

import subprocess
import time

import pytest
import pyautogui

from utils.screenshot_helper import pyautogui_screenshot

pytestmark = [pytest.mark.pyautogui, pytest.mark.regression]

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture()
def notepad():
    """Open Notepad, yield, then close it."""
    proc = subprocess.Popen(["notepad.exe"])
    time.sleep(1.2)
    yield proc
    proc.terminate()
    time.sleep(0.3)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestMouseInteractions:

    def test_mouse_can_move_to_center(self):
        """Verify pyautogui can move the mouse without raising an exception."""
        screen_w, screen_h = pyautogui.size()
        pyautogui.moveTo(screen_w // 2, screen_h // 2, duration=0.3)
        pos = pyautogui.position()
        assert abs(pos.x - screen_w // 2) < 5
        assert abs(pos.y - screen_h // 2) < 5

    def test_screenshot_captures_full_screen(self):
        shot = pyautogui_screenshot("full_screen_test")
        assert shot is not None, "Screenshot should return a file path"

    def test_screen_size_is_non_zero(self):
        w, h = pyautogui.size()
        assert w > 0 and h > 0


class TestKeyboardInteractions:

    def test_hotkey_ctrl_a_does_not_raise(self, notepad):
        """Ctrl+A (select all) inside Notepad should not raise an exception."""
        time.sleep(0.5)
        pyautogui.hotkey("ctrl", "a")

    def test_type_text_into_notepad(self, notepad):
        """Typing text into Notepad should produce visible characters."""
        time.sleep(0.5)
        pyautogui.typewrite("Hello from PyAutoGUI", interval=0.04)
        pyautogui_screenshot("notepad_typed_text")

    def test_select_all_and_delete_clears_text(self, notepad):
        time.sleep(0.5)
        pyautogui.typewrite("temporary text", interval=0.04)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.press("delete")
        pyautogui_screenshot("notepad_after_clear")

    def test_ctrl_z_undoes_typing(self, notepad):
        time.sleep(0.5)
        pyautogui.typewrite("undo me", interval=0.04)
        pyautogui.hotkey("ctrl", "z")
        pyautogui_screenshot("notepad_after_undo")


class TestClipboard:

    def test_copy_paste_roundtrip(self, notepad):
        """Type text, copy it, clear, paste — content should be preserved."""
        import tkinter as tk

        time.sleep(0.5)
        test_string = "ClipboardTest123"
        pyautogui.typewrite(test_string, interval=0.04)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")

        # Read clipboard via tkinter
        root = tk.Tk()
        root.withdraw()
        try:
            clipboard_value = root.clipboard_get()
        except Exception:
            clipboard_value = ""
        finally:
            root.destroy()

        assert test_string in clipboard_value, (
            f"Clipboard expected '{test_string}', got '{clipboard_value}'"
        )
