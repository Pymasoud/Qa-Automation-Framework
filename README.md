# QA Automation Framework

[![CI](https://github.com/Pymasoud/Qa-Automation-Framework/actions/workflows/ci.yml/badge.svg)](https://github.com/Pymasoud/Qa-Automation-Framework/actions/workflows/ci.yml)

A Selenium-based end-to-end test suite for [saucedemo.com](https://www.saucedemo.com), built with Python and Pytest. It follows the Page Object Model pattern to keep tests readable and maintainable, and runs automatically in GitHub Actions on every push and pull request.

## Tech Stack

| Tool | Version |
|---|---|
| Python | 3.11 |
| Selenium | 4.x |
| Pytest | 7.x+ |
| GitHub Actions | CI/CD |
| Architecture | Page Object Model |

## Project Structure

```
QA Automation Framework/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI pipeline
├── pages/
│   ├── base_page.py        # Shared wait helpers and driver wrapper
│   ├── login_page.py       # Login page interactions
│   ├── inventory_page.py   # Product listing page interactions
│   ├── cart_page.py        # Shopping cart interactions
│   └── checkout_page.py    # Checkout flow interactions
├── tests/
│   ├── test_login.py       # Login test cases
│   ├── test_inventory.py   # Inventory/product test cases
│   └── test_checkout.py    # End-to-end checkout test cases
├── conftest.py             # Pytest fixtures (headless Chrome driver)
├── requirements.txt        # Python dependencies
└── README.md
```

## Installation and Local Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests with a verbose HTML report
pytest tests/ -v --html=report.html --self-contained-html

# Run a single test file
pytest tests/test_login.py -v
```

The HTML report is saved to `report.html` in the project root after each run.

## What Is Tested

- **Login** — valid credentials redirect to inventory; wrong password and locked-out accounts each show the correct inline error message.
- **Inventory** — products are visible after login; sorting A-Z and by price low-to-high produce the correct order; adding a product increments the cart badge.
- **Checkout** — the full purchase flow completes and shows the confirmation screen; the cart reflects the exact item added; submitting checkout without customer info triggers a validation error.

## Headless Chrome Note

Selenium 4 ships with **selenium-manager**, which downloads and manages the correct ChromeDriver automatically — no manual driver installation needed. The `conftest.py` fixture uses `--headless=new` (Chrome 112+) together with `--no-sandbox` and `--disable-dev-shm-usage` so the suite runs identically on a local machine and inside the GitHub Actions Ubuntu runner without any extra setup.
