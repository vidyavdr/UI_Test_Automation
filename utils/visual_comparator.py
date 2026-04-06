"""
utils/visual_comparator.py
--------------------------
Image-based visual regression helpers.
Compares a freshly captured screenshot against a stored baseline.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional, Tuple

from PIL import Image, ImageChops, ImageFilter

logger = logging.getLogger(__name__)

BASELINE_DIR = Path(__file__).resolve().parent.parent / "reports" / "baselines"
DIFF_DIR = Path(__file__).resolve().parent.parent / "reports" / "diffs"


def _ensure_dirs() -> None:
    BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    DIFF_DIR.mkdir(parents=True, exist_ok=True)


def save_baseline(image_path: str, name: str) -> str:
    """Copy a screenshot as the baseline for future comparisons."""
    _ensure_dirs()
    dest = BASELINE_DIR / f"{name}.png"
    Image.open(image_path).save(str(dest))
    logger.info("Baseline saved: %s", dest)
    return str(dest)


def compare_to_baseline(
    image_path: str,
    name: str,
    threshold: float = 0.02,
) -> Tuple[bool, float]:
    """
    Compare image_path against the stored baseline for `name`.

    Returns:
        (passed, diff_ratio)  — passed is True when diff_ratio <= threshold.
    """
    _ensure_dirs()
    baseline_path = BASELINE_DIR / f"{name}.png"
    if not baseline_path.exists():
        logger.warning("No baseline for '%s'; saving current as baseline.", name)
        save_baseline(image_path, name)
        return True, 0.0

    baseline = Image.open(str(baseline_path)).convert("RGB")
    current = Image.open(image_path).convert("RGB")

    if baseline.size != current.size:
        current = current.resize(baseline.size, Image.LANCZOS)

    diff = ImageChops.difference(baseline, current)
    diff_pixels = sum(diff.convert("L").getdata())
    total_pixels = baseline.size[0] * baseline.size[1] * 255
    diff_ratio = diff_pixels / total_pixels

    # Save diff image for inspection
    diff_path = DIFF_DIR / f"{name}_diff.png"
    diff.save(str(diff_path))

    passed = diff_ratio <= threshold
    logger.info(
        "Visual compare '%s': diff=%.4f threshold=%.4f -> %s",
        name, diff_ratio, threshold, "PASS" if passed else "FAIL",
    )
    return passed, diff_ratio
