# UI Test Automation Suite

**Python · Selenium WebDriver · PyAutoGUI · pytest**  
Personal Project | 2025

---

## Overview

A comprehensive UI test automation suite combining **Selenium WebDriver** for browser-based functional testing and **PyAutoGUI** for desktop UI automation. Tests are structured with `pytest` using fixtures and parametrisation, with defect tracking managed via a Jira-style issue log on GitHub Projects.

---

## Project Structure

```
ui-test-automation-suite/
├── tests/
│   ├── selenium/               # Browser-based Selenium tests
│   │   ├── test_login_form.py
│   │   ├── test_registration_form.py
│   │   ├── test_navigation_flows.py
│   │   └── test_error_states.py
│   ├── pyautogui/              # Desktop UI automation tests
│   │   ├── test_calculator_basic.py
│   │   ├── test_calculator_visual_regression.py
│   │   └── test_desktop_interactions.py
│   └── fixtures/
│       ├── conftest.py
│       └── test_data.py
├── pages/                      # Page Object Model (POM) classes
│   ├── base_page.py
│   ├── login_page.py
│   ├── registration_page.py
│   └── navigation_page.py
├── utils/
│   ├── driver_factory.py       # WebDriver setup for Chrome & Firefox
│   ├── screenshot_helper.py
│   ├── visual_comparator.py
│   └── logger.py
├── reports/                    # Test results & screenshots (gitignored)
├── docs/
│   └── ISSUE_LOG.md            # Jira-style defect log
├── conftest.py                 # Root-level pytest configuration
├── pytest.ini                  # pytest settings
├── requirements.txt
└── README.md
```

---

## Features

### Selenium WebDriver Tests
- Web form validation (input fields, required fields, format checks)
- Error state assertions (inline errors, toast notifications, disabled states)
- Navigation flow testing across multi-step workflows
- Cross-browser execution on **Chrome** and **Firefox** via WebDriver Manager

### PyAutoGUI Desktop Tests
- Keyboard and mouse simulation for the **Windows Standard Calculator**
- Screenshot capture and automated visual regression checks
- Image-based element detection using `pyautogui.locateOnScreen()`

### Test Infrastructure
- `pytest` fixtures with setup/teardown lifecycle management
- Parametrised tests via `@pytest.mark.parametrize`
- HTML test reports via `pytest-html`
- Defect tracking in `docs/ISSUE_LOG.md` (Jira-style format)

---

## Setup

### Prerequisites
- Python 3.10+
- Google Chrome and/or Firefox installed
- Windows OS (for PyAutoGUI/Calculator tests)

### Installation

```bash
git clone https://github.com/yourusername/ui-test-automation-suite.git
cd ui-test-automation-suite
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## Running Tests

### All tests
```bash
pytest
```

### Selenium tests only
```bash
pytest tests/selenium/ -v
```

### PyAutoGUI tests only
```bash
pytest tests/pyautogui/ -v
```

### Run on a specific browser
```bash
pytest tests/selenium/ --browser=firefox -v
```

### Generate HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run parametrised tests with markers
```bash
pytest -m "smoke" -v
pytest -m "regression" -v
```

---

## Configuration

Edit `pytest.ini` to set default options, or pass CLI flags at runtime.  
Browser selection is handled via the `--browser` custom CLI option in `conftest.py`.

---

## Issue Log

Defects and observations are tracked in [`docs/ISSUE_LOG.md`](docs/ISSUE_LOG.md) using a Jira-style format (ID, summary, steps to reproduce, severity, status).

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| `selenium` | Browser automation & WebDriver control |
| `webdriver-manager` | Auto-manages ChromeDriver / GeckoDriver binaries |
| `pyautogui` | Desktop GUI automation (keyboard, mouse, screenshots) |
| `pytest` | Test runner, fixtures, parametrisation |
| `pytest-html` | HTML test report generation |
| `Pillow` | Image processing for visual regression |
| `python-dotenv` | Environment variable management |

---

## License

MIT
