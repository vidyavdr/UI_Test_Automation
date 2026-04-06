"""
utils/screenshot_helper.py
--------------------------
Helpers for capturing screenshots from both Selenium and PyAutoGUI tests.
All screenshots are saved under reports/screenshots/.
"""

from __future__ import annotations

import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "reports" / "screenshots"


def _ensure_dir() -> Path:
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    return SCREENSHOT_DIR


def _timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")


def selenium_screenshot(driver, name: str) -> Optional[str]:
    """
    Save a Selenium WebDriver screenshot.

    Args:
        driver: Active WebDriver instance.
        name:   Descriptive name for the file (no extension needed).

    Returns:
        Absolute path to saved PNG, or None on failure.
    """
    path = _ensure_dir() / f"{name}_{_timestamp()}.png"
    try:
        driver.save_screenshot(str(path))
        logger.info("Screenshot saved: %s", path)
        return str(path)
    except Exception as exc:
        logger.warning("Screenshot failed (%s): %s", name, exc)
        return None


def pyautogui_screenshot(name: str) -> Optional[str]:
    """
    Save a full-screen PyAutoGUI screenshot.

    Args:
        name: Descriptive name for the file (no extension needed).

    Returns:
        Absolute path to saved PNG, or None on failure.
    """
    try:
        import pyautogui  # noqa: PLC0415

        path = _ensure_dir() / f"{name}_{_timestamp()}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(str(path))
        logger.info("PyAutoGUI screenshot saved: %s", path)
        return str(path)
    except Exception as exc:
        logger.warning("PyAutoGUI screenshot failed (%s): %s", name, exc)
        return None
