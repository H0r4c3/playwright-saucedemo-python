# Automated Testing Suite - [Project Name]

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Playwright](https://img.shields.io/badge/playwright-1.40+-green.svg)](https://playwright.dev/python/)
[![pytest](https://img.shields.io/badge/pytest-7.4+-red.svg)](https://pytest.org/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> **Automated end-to-end testing suite for [Website Name] using Playwright with Python**

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Test Coverage](#test-coverage)
- [Writing New Tests](#writing-new-tests)
- [Test Reports](#test-reports)
- [CI/CD Integration](#cicd-integration)
- [Troubleshooting](#troubleshooting)
- [Best Practices](#best-practices)
- [Contributing](#contributing)
- [Contact](#contact)

---

## 🎯 Overview

This project provides comprehensive automated testing for [Website URL] using:
- **Playwright** for browser automation
- **Python** as the programming language
- **pytest** as the test framework
- **Page Object Model (POM)** design pattern for maintainability

### What is Tested?
- ✅ User authentication (login/logout)
- ✅ Product search and filtering
- ✅ Shopping cart operations
- ✅ Checkout process
- ✅ Form validations
- ✅ Responsive design (mobile/tablet/desktop)

---

## ✨ Features

### 🎨 **Professional Test Suite**
- Page Object Model (POM) architecture
- Detailed test scenarios with clear naming
- Comprehensive test coverage
- Data-driven testing with parametrization

### 📊 **Rich Reporting**
- HTML test reports with screenshots
- Timestamped results folders (complete history)
- Video recordings on test failure
- Detailed logs for debugging

### 🎯 **Best Practices**
- Automatic screenshot capture on failure
- Configurable test execution (headed/headless)
- Cross-browser testing support (Chrome, Firefox, Safari)
- Parallel test execution support

### 🔧 **Easy to Use**
- Simple setup with virtual environment
- Clear documentation and examples
- Customizable configuration
- Ready for CI/CD integration

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9 or higher**
  ```bash
  python --version
  # Output: Python 3.9.x or higher
  ```

- **pip** (Python package manager)
  ```bash
  pip --version
  ```

- **Git** (for cloning the repository)
  ```bash
  git --version
  ```

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/your-project-name.git
cd your-project-name
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Playwright Browsers

```bash
playwright install
```

**Note:** This downloads Chromium, Firefox, and WebKit browsers (~400MB)

### Step 5: Configure Environment Variables

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your credentials
# Windows: notepad .env
# Mac/Linux: nano .env
```

Edit `.env` file:
```env
BASE_URL=https://your-website-url.com
TEST_EMAIL=your-test-email@example.com
TEST_PASSWORD=your-test-password
BROWSER=chromium
HEADLESS=false
```

### ✅ Verify Installation

```bash
pytest --version
playwright --version
```

---

## 📁 Project Structure

```
project-root/
│
├── tests/                          # Test files
│   ├── __init__.py
│   ├── test_login.py              # Login tests
│   ├── test_search.py             # Search tests
│   ├── test_cart.py               # Shopping cart tests
│   └── test_checkout.py           # Checkout tests
│
├── pages/                          # Page Object Model
│   ├── __init__.py
│   ├── base_page.py               # Base page class
│   ├── login_page.py              # Login page object
│   ├── home_page.py               # Home page object
│   ├── product_page.py            # Product page object
│   └── cart_page.py               # Cart page object
│
├── utils/                          # Utility functions
│   ├── __init__.py
│   ├── helpers.py                 # Helper functions
│   └── test_data.py               # Test data
│
├── config/                         # Configuration
│   ├── __init__.py
│   └── config.py                  # Configuration loader
│
├── results_Playwright/            # Test results (auto-generated)
│   ├── 2025-11-24_15-30-45/      # Timestamped results
│   │   ├── test-report.html
│   │   ├── test-logs.log
│   │   ├── screenshots/
│   │   └── videos/
│   └── 2025-11-24_16-20-10/
│
├── .env                           # Environment variables (not in git)
├── .env.example                   # Environment template
├── .gitignore                     # Git ignore file
├── pytest.ini                     # Pytest configuration
├── conftest.py                    # Global fixtures and hooks
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

---

## ⚙️ Configuration

### pytest.ini

Main test configuration file. Customize:

```ini
[pytest]
addopts =
    --headed               # Show browser (change to remove for headless)
    --browser chromium     # Browser: chromium/firefox/webkit
    --slowmo=500          # Slow down execution (milliseconds)
```

### .env

Environment-specific configuration:

```env
BASE_URL=https://your-site.com     # Target website
TEST_EMAIL=user@example.com        # Test account email
TEST_PASSWORD=password123          # Test account password
BROWSER=chromium                   # Default browser
HEADLESS=false                     # Show/hide browser
```

### conftest.py

Global fixtures and hooks. Already configured for:
- ✅ Timestamped results folders
- ✅ Automatic screenshots on failure
- ✅ Beautiful test execution banners
- ✅ Video recording on failure

---

## 🧪 Running Tests

### Run All Tests

```bash
pytest
```

### Run Specific Test File

```bash
pytest tests/test_login.py
```

### Run Specific Test Function

```bash
pytest tests/test_login.py::test_successful_login
```

### Run Tests by Marker

```bash
# Run only smoke tests
pytest -m smoke

# Run only critical tests
pytest -m critical

# Run only regression tests
pytest -m regression
```

### Run with Different Browser

```bash
pytest --browser firefox
pytest --browser webkit
```

### Run in Headless Mode

```bash
pytest --browser chromium --headless
```

### Run with Slower Execution (for debugging)

```bash
pytest --slowmo=1000
```

### Run Tests in Parallel

```bash
# First install: pip install pytest-xdist
pytest -n auto        # Use all CPU cores
pytest -n 4           # Use 4 parallel workers
```

### Run Last Failed Tests Only

```bash
pytest --lf           # Last failed
pytest --ff           # Failed first, then others
```

### Generate Verbose Output

```bash
pytest -v             # Verbose
pytest -vv            # More verbose
pytest -s             # Show print statements
```

---

## 📊 Test Coverage

### Current Test Coverage

| Module | Tests | Status | Coverage |
|--------|-------|--------|----------|
| **Authentication** | 5 | ✅ Passing | Login, Logout, Validation |
| **Search** | 8 | ✅ Passing | Search, Filters, Sorting |
| **Product** | 6 | ✅ Passing | View, Details, Add to Cart |
| **Cart** | 7 | ✅ Passing | Add, Remove, Update Quantity |
| **Checkout** | 4 | ✅ Passing | Form, Payment, Confirmation |
| **Total** | **30** | **✅** | **Comprehensive** |

### Test Categories

#### 🚀 **Smoke Tests** (`@pytest.mark.smoke`)
Quick tests to verify critical functionality (5-10 minutes)
```bash
pytest -m smoke
```

#### 🔄 **Regression Tests** (`@pytest.mark.regression`)
Full test suite to verify no regressions (30-60 minutes)
```bash
pytest -m regression
```

#### ⚡ **Critical Tests** (`@pytest.mark.critical`)
Tests for critical business paths (10-15 minutes)
```bash
pytest -m critical
```

---

## 📝 Writing New Tests

### Step 1: Create Page Object

**File:** `pages/new_page.py`

```python
from pages.base_page import BasePage
from playwright.sync_api import expect

class NewPage(BasePage):
    # Locators
    ELEMENT = "[data-test='element']"
    
    def __init__(self, page):
        super().__init__(page)
        self.url = f"{self.config.BASE_URL}/new-page"
    
    def navigate(self):
        self.page.goto(self.url)
    
    def perform_action(self):
        self.click(self.ELEMENT)
```

### Step 2: Create Test File

**File:** `tests/test_new_feature.py`

```python
import pytest
from pages.new_page import NewPage

class TestNewFeature:
    
    @pytest.mark.smoke
    def test_basic_functionality(self, page):
        """Test basic functionality"""
        new_page = NewPage(page)
        new_page.navigate()
        new_page.perform_action()
        # Add assertions
        
    @pytest.mark.regression
    def test_edge_case(self, page):
        """Test edge case scenario"""
        # Test implementation
        pass
```

### Step 3: Run Your New Tests

```bash
pytest tests/test_new_feature.py -v
```

---

## 📈 Test Reports

### HTML Report

After running tests, open the HTML report:

**Location:** `results_Playwright/[timestamp]/test-report.html`

**Features:**
- ✅ Test results summary
- ✅ Pass/Fail status for each test
- ✅ Execution time
- ✅ Failure details with stack traces
- ✅ Screenshots (on failure)

### Test Logs

Detailed logs are available at:

**Location:** `results_Playwright/[timestamp]/test-logs.log`

**Contains:**
- Test execution steps
- Browser actions
- Errors and warnings
- Timestamps

### Screenshots

Screenshots are automatically captured on test failure:

**Location:** `results_Playwright/[timestamp]/screenshots/`

**Format:** `failure_[test_name]_[timestamp].png`

### Videos

Test execution videos (on failure only):

**Location:** `results_Playwright/[timestamp]/videos/`

**Format:** WebM video files

---

## 🔄 CI/CD Integration

### GitHub Actions

**File:** `.github/workflows/tests.yml`

```yaml
name: Playwright Tests

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        playwright install --with-deps
    
    - name: Run tests
      run: pytest --browser chromium --headless
    
    - name: Upload test results
      if: always()
      uses: actions/upload-artifact@v3
      with:
        name: test-results
        path: results_Playwright/
```

---

## 🔧 Troubleshooting

### Issue: Playwright browsers not installed

**Error:** `Executable doesn't exist`

**Solution:**
```bash
playwright install
```

---

### Issue: Tests not appearing in VS Code Test Explorer

**Solution:**
1. Check `pytest.ini` has correct `testpaths`
2. Reload VS Code window (Ctrl+Shift+P → "Reload Window")
3. Install Python Test Explorer extension

---

### Issue: Import errors

**Error:** `ModuleNotFoundError: No module named 'pages'`

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

---

### Issue: Tests running too fast

**Solution:**
```bash
# Add slowmo parameter
pytest --slowmo=1000  # 1 second delay
```

---

### Issue: SSL/Certificate errors

**Solution:**
Update Playwright:
```bash
pip install --upgrade playwright
playwright install
```

---

### Issue: Tests fail only in CI/CD

**Solution:**
1. Ensure headless mode is enabled in CI
2. Check browser compatibility
3. Increase timeouts in `conftest.py`

---

## 💡 Best Practices

### ✅ DO's

- ✅ Use Page Object Model for better maintainability
- ✅ Keep test names descriptive and clear
- ✅ Use `data-test` attributes for stable selectors
- ✅ Add markers (@pytest.mark.smoke) to categorize tests
- ✅ Keep tests independent (no dependencies between tests)
- ✅ Use fixtures for common setup
- ✅ Add assertions with clear error messages
- ✅ Handle waits properly (wait for elements)
- ✅ Clean up test data after tests

### ❌ DON'Ts

- ❌ Don't use hard-coded waits (`time.sleep()`)
- ❌ Don't rely on test execution order
- ❌ Don't commit credentials to Git
- ❌ Don't use absolute paths
- ❌ Don't test too many things in one test
- ❌ Don't ignore test failures
- ❌ Don't use fragile selectors (like XPath with positions)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Write tests for your changes
4. Ensure all tests pass (`pytest`)
5. Commit your changes (`git commit -m 'Add new feature'`)
6. Push to the branch (`git push origin feature/new-feature`)
7. Open a Pull Request

---

## 📧 Contact

**Project Maintainer:** [Your Name]  
**Email:** your.email@example.com  
**GitHub:** [@your-username](https://github.com/your-username)  
**LinkedIn:** [Your LinkedIn](https://linkedin.com/in/your-profile)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Playwright](https://playwright.dev/) - Browser automation framework
- [pytest](https://pytest.org/) - Testing framework
- [Python](https://python.org/) - Programming language

---

## 📚 Additional Resources

### Documentation
- [Playwright Python Docs](https://playwright.dev/python/)
- [pytest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://playwright.dev/python/docs/pom)

### Tutorials
- [Playwright Python Tutorial](https://playwright.dev/python/docs/intro)
- [pytest Best Practices](https://docs.pytest.org/en/stable/goodpractices.html)

### Support
- [Playwright Discord](https://aka.ms/playwright/discord)
- [Stack Overflow - Playwright](https://stackoverflow.com/questions/tagged/playwright)

---

## 🎯 Quick Reference

### Common Commands

```bash
# Setup
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
playwright install

# Run Tests
pytest                              # All tests
pytest -m smoke                     # Smoke tests only
pytest tests/test_login.py          # Specific file
pytest --headed                     # Show browser
pytest --browser firefox            # Different browser
pytest -v                           # Verbose output
pytest -n auto                      # Parallel execution

# Debugging
pytest -s                           # Show print statements
pytest --slowmo=1000                # Slow execution
pytest --lf                         # Rerun last failed
pytest --pdb                        # Drop to debugger on failure
```

---

## 📊 Test Execution Time

| Test Suite | Duration | Tests |
|------------|----------|-------|
| Smoke | ~5 min | 10 tests |
| Critical | ~15 min | 20 tests |
| Full Regression | ~45 min | 50+ tests |

---

## 🏆 Project Status

- ✅ **Active Development**
- ✅ Tests: 30+ automated tests
- ✅ Coverage: Major user flows covered
- ✅ Maintenance: Regularly updated
- ✅ CI/CD: GitHub Actions integrated

---

**Last Updated:** November 2025  
**Version:** 1.0.0  
**Status:** Production Ready ✅

---

Made with ❤️ using Playwright and Python
