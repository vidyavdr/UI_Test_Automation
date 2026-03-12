# Issue Log — UI Test Automation Suite

Defects and observations tracked in Jira-style format.  
**Status values:** `Open` | `In Progress` | `Fixed` | `Won't Fix` | `Duplicate`

---

## Open Issues

| ID | Summary | Severity | Status |
|----|---------|----------|--------|
| [UI-003](#ui-003) | Calculator display value unreadable via clipboard on Windows 11 | Medium | Open |
| [UI-005](#ui-005) | demoqa.com registration form returns 500 on valid submit intermittently | Low | Open |

---

## Resolved Issues

| ID | Summary | Severity | Status |
|----|---------|----------|--------|
| [UI-001](#ui-001) | Login flash message not visible on implicit wait timeout | High | Fixed |
| [UI-002](#ui-002) | Firefox driver path not resolved by WebDriver Manager on CI | High | Fixed |
| [UI-004](#ui-004) | Visual baseline diff fails on HiDPI displays due to resolution mismatch | Medium | Fixed |

---

## Issue Details

---

### UI-001

**Summary:** Login flash message not visible on implicit wait timeout  
**Reported:** 2025-03-10  
**Severity:** High  
**Status:** ✅ Fixed (2025-03-11)

**Steps to Reproduce:**
1. Navigate to `https://the-internet.herokuapp.com/login`
2. Submit invalid credentials
3. Assert `#flash` element is visible within 3 seconds

**Expected:** Flash message element is visible immediately after redirect  
**Actual:** `TimeoutException` — element present in DOM but not yet visible

**Root Cause:** Flash message uses a CSS fade-in animation; `presence_of_element_located` matched before opacity > 0  
**Fix:** Replaced `presence_of_element_located` with `visibility_of_element_located` in `BasePage.find_visible()`  
**Commit:** `fix: use visibility_of_element_located for flash message assertion`

---

### UI-002

**Summary:** Firefox driver path not resolved by WebDriver Manager on CI  
**Reported:** 2025-03-12  
**Severity:** High  
**Status:** ✅ Fixed (2025-03-13)

**Steps to Reproduce:**
1. Run `pytest tests/selenium/ --browser=firefox` in a GitHub Actions environment
2. Observe `WebDriverException: 'geckodriver' executable needs to be in PATH`

**Expected:** `webdriver-manager` downloads and resolves GeckoDriver automatically  
**Actual:** Driver binary downloaded but not passed to `Service` correctly

**Root Cause:** `GeckoDriverManager().install()` returns a path but `Service` was not instantiated with it  
**Fix:** Updated `DriverFactory._firefox_driver()` to pass the install path to `FirefoxService()`  
**Commit:** `fix: pass geckodriver path to FirefoxService in DriverFactory`

---

### UI-003

**Summary:** Calculator display value unreadable via clipboard on Windows 11  
**Reported:** 2025-03-18  
**Severity:** Medium  
**Status:** 🔴 Open

**Steps to Reproduce:**
1. Open Calculator via `subprocess.Popen(["calc.exe"])`
2. Press `5 + 3 =`
3. Attempt `Ctrl+C` to copy result to clipboard
4. Read clipboard with `tkinter.Tk().clipboard_get()`

**Expected:** Returns `"8"`  
**Actual:** Clipboard is empty — Calculator on Windows 11 does not expose result via `Ctrl+C` in Standard mode

**Workaround:** Use Windows UI Automation (`pywinauto`) to read the `CalculatorResults` control's `Name` property  
**Notes:** Investigating `pywinauto.Application(backend="uia").connect(title_re="Calculator")` as a replacement

---

### UI-004

**Summary:** Visual baseline diff fails on HiDPI displays due to resolution mismatch  
**Reported:** 2025-03-20  
**Severity:** Medium  
**Status:** ✅ Fixed (2025-03-21)

**Steps to Reproduce:**
1. Create baseline on a 1080p monitor
2. Run regression on a 4K monitor with 150% DPI scaling
3. Compare screenshots

**Expected:** Diff ratio ≤ 1%  
**Actual:** Diff ratio > 60% due to resolution mismatch

**Root Cause:** `pyautogui.screenshot()` captures at physical resolution; baselines were taken at logical resolution  
**Fix:** Added resize step in `visual_comparator.compare()` to normalise both images to baseline dimensions before diffing  
**Commit:** `fix: normalise screenshot to baseline dimensions before pixel diff`

---

### UI-005

**Summary:** demoqa.com registration form returns 500 on valid submit intermittently  
**Reported:** 2025-03-22  
**Severity:** Low  
**Status:** 🔴 Open

**Steps to Reproduce:**
1. Fill all required fields with valid data
2. Click submit
3. Observe success modal — approximately 1 in 5 runs shows a 500 page instead

**Expected:** Success modal appears  
**Actual:** Page redirects to a generic 500 error page

**Notes:** Likely a flaky external test site (`demoqa.com`) issue; not a test code defect.  
Mitigation: wrap assertion in retry logic via `pytest-rerunfailures`.  
Will not fix in framework — tracked for awareness.

---

*Last updated: 2025-03-22*
