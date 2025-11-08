# TMDB Discover - QA Automation Test Suite

Automated test suite for the TMDB Discover web application using Python, Pytest, and Selenium.

## Prerequisites

- Python 3.9 or higher installed
- Google Chrome browser installed
- Git (optional, for cloning the repository)

## Installation

### 1. Clone or Download the Project

### 2. Install Dependencies
Run command line:

pip install -r requirements.txt

This installs the following packages:
- pytest - Test framework
- selenium - Browser automation
- pytest-html - HTML report generation
- requests - HTTP requests
- webdriver-manager - Automatic ChromeDriver management

## Running Tests

### Run All Tests
Run command line:

pytest

This will execute all test cases, generate an HTML report in `reports/report.html`, create a log file in `logs/test_execution.log`, and show results in the console.

---

## Project Structure

rr-qa-automation-assignment/
├── config/
│   └── config.py                 # Configuration settings
├── pages/
│   └── discover_page.py          # Page Object Model
├── tests/
│   ├── test_filters.py           # Filter functionality tests
│   ├── test_pagination.py        # Pagination tests
│   ├── test_negative.py          # Known issues tests
│   └── test_api.py               # API health check
├── utils/
│   ├── browser_helper.py         # WebDriver management
├── reports/                       # HTML reports (auto-generated)
├── logs/                          # Test execution logs
├── conftest.py                    # Pytest fixtures
├── pytest.ini                     # Pytest configuration
├── requirements.txt               # Dependencies
└── README.md                      # This file

---

## Known Issues (Documented)

These are expected failures marked as XFAIL in the test suite:

1. Direct URL Access: Accessing category URLs directly (e.g., `/popular`, `/trend`) may not work as expected
2. Last Page Pagination: The last few pages of pagination may not function properly

These issues are documented in the assignment and are tested as negative test cases.

---

## Troubleshooting

### Chrome Not Found

Make sure Google Chrome is installed. Download from: https://www.google.com/chrome/

---

## TODO

The test suite focuses on functional validation of the TMDB Discover application, prioritizing features such as filtering and pagination. Tests are organized by functionality and use markers for flexible execution.

- Add webscrapping capabilities for rating filter. This item as not validated since there is no form to validate if rating is correct in the displayed movies. You can set the number of starts but that information does not appear on the displayed movie information.
- Add robust testing for the search bar (special characters, prohibited values, etc.)
- Some tests can be made more generic to cover more scenarios i.e. test_movies_filter_displays_results and test_tv_shows_filter_displays_results