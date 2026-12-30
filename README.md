# SauceDemo UI Automation Framework

A Selenium WebDriver automation framework built with **Python, Pytest, and Page Object Model (POM)** for testing the [SauceDemo / Swag Labs](https://www.saucedemo.com/) e-commerce application.

The project demonstrates reusable page objects, Pytest fixtures, functional UI testing, PDF receipt validation, HTML reports, screenshots on failure, parallel execution, and headless Chrome testing.

## Tech Stack

- Python 3.13 (developed using Python 3.13.5)
- Selenium WebDriver with Google Chrome
- Pytest
- pytest-html for HTML reporting
- pytest-xdist for parallel execution
- pypdf for receipt content validation
- Visual Studio Code

## Automated Scenarios

| Area | Scenario |
| --- | --- |
| Login | Valid login |
| Login | Invalid login and error validation |
| Inventory | Product sorting: price low to high |
| Inventory | Product sorting: name Z to A |
| Checkout | Add product, verify cart, and complete checkout |
| Receipt | Compare checkout products with generated PDF receipt |
| PDF | Validate PDF structure/content (when a receipt is available) |
| Session | Logout cleanup after authenticated tests |

## Project Structure

```text
Pytest_Selenium_Framework_SauceDemo/
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_checkout.py
│   └── test_pdf.py
├── utilities/
│   └── pdf_reader.py
├── downloads/                # Generated receipts (local)
├── reports/                  # HTML reports and failure screenshots
├── conftest.py               # Browser and logout fixtures; reporting hook
├── pytest.ini                # Test discovery, markers, and logging
├── requirements.txt          # Framework required files or packages
└── README.md
```

> The tree reflects the framework described during development. Adjust it if your repository uses different filenames or folders.

## Prerequisites

- Python 3.13 or another compatible Python version
- Google Chrome
- Git (for cloning)

Recent Selenium versions normally manage ChromeDriver through Selenium Manager. Make sure Chrome is installed and compatible with the installed Selenium version.

## Local Setup (Windows PowerShell)

Clone your repository and enter its directory:

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd Pytest_Selenium_Framework_SauceDemo
```

Or open your existing project folder in VS Code.

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, select the virtual environment interpreter in VS Code or adjust the execution policy for the current process according to your machine's security policy.

## Run Tests

Run all tests sequentially:

```powershell
python -m pytest tests -v
```

Run one test module:

```powershell
python -m pytest tests/test_checkout.py -v
```

Run the smoke suite:

```powershell
python -m pytest tests -m smoke -v
```

Run the regression suite:

```powershell
python -m pytest tests -m regression -v
```

Run tests in parallel with three workers:

```powershell
python -m pytest tests -n 3 -v
```

Run headless tests (requires the custom `--headless` option registered in `conftest.py`):

```powershell
python -m pytest tests -n 3 -v --headless
```

The `-m` option selects tests by marker. The `-n` option sets the number of pytest-xdist worker processes, not the number of test cases.

## HTML Reports

Generate a self-contained HTML report:

```powershell
python -m pytest tests -m regression -n 3 -v --html=reports/regression_report.html --self-contained-html
```

Open `reports/regression_report.html` after execution. The framework also logs successful validation steps and can attach screenshots when a test fails.

## PDF Receipt Validation

The checkout test captures product information from the Checkout Overview page before finishing the order. After generating and downloading the PDF receipt, it extracts receipt details using `pypdf` and compares normalized product names and prices.

Receipt filenames are dynamic, for example:

```text
swag-labs-order-2026-12-29_15-40-01.pdf
```

Use a newly downloaded receipt from the same checkout run rather than a stale file. For parallel runs, configure a separate download directory per test or worker to avoid collisions. A standalone PDF test that reads an existing receipt is not fully independent unless the receipt is provided as a controlled test fixture.

## Framework Design

- **Page Object Model:** Page locators and actions live in `pages/`; assertions live in `tests/`.
- **Fixtures:** `conftest.py` provides browser setup/teardown and optional logout cleanup.
- **Markers:** `smoke` covers critical flows; `regression` covers the broader suite. Tests may have both markers.
- **Reporting:** `pytest-html` creates reports; Python logging records validation steps.
- **Failure evidence:** A Pytest hook can capture browser screenshots on test failures.
- **Execution:** pytest-xdist distributes selected tests across worker processes.

## VS Code Debugging

Use the `.vscode/launch.json` configurations in your local project to run or debug Pytest. For reliable breakpoints, run tests sequentially rather than through xdist workers.

## Notes and Good Practices

- Use only public SauceDemo practice credentials. Do not commit real credentials, secrets, or tokens.
- Add `venv/`, `.venv/`, `__pycache__/`, `.pytest_cache/`, `reports/`, and `downloads/` to `.gitignore`.
- Keep tests independent so they can run in any order and in parallel.
- Verify Chrome behavior in both headed and headless modes.
- Keep generated receipts and screenshots out of version control unless they are intentionally curated test fixtures.

## Future Enhancements

- CSV/JSON data-driven tests with `pytest.mark.parametrize`
- Additional cart and checkout negative scenarios
- Dedicated configuration management
- GitHub Actions or Jenkins CI/CD pipeline

## Application Under Test

[SauceDemo / Swag Labs](https://www.saucedemo.com/)
