# Testing Documentation

## What is your testing strategy?

My testing strategy is built around risk-based tests. I prioritized filtering and pagination while diving the tests scnearios into normal and robust. Normal scenarios are tests with known values while robust scenarios are trying to test edge cases and known-issues.

The strategy includes:

**Positive Testing**: Validating that all filtering options work as expected and display results. This covers the happy path scenarios that users will encounter most often.

**Negative Testing**: Specifically targeting the known issues mentioned in the assignment (direct URL access and last page pagination). Rather than treating these as failures, I've marked them as expected failures using pytest's xfail mechanism to document that these are known limitations.

**Data Validation**: I implemented web scraping to validate that the actual content (titles, genres, years) is present and correct. This could provide deeper test coverage in a CI pipeline.

**Progressive Testing**: I organized tests by priority using pytest markers (normal, robust, filters, pagination, negative, api). This allows segmented testing blocks and helps keeping tests cases maintainable. Once in a CI you could run just one set of tests depending on the necessesities of the user.

Given the time constraint, I was not able to implement testing for rating and search bar. These two should be considered for futher test cases.

---

## Which cases did you generate? And why?

I generated test cases across five main categories given the "requirements" I could "deduce" from the webpage:

**1. Category Filter Tests**
- Checks all categories
- Why: These are primary navigation options and likely one of the first thing users interact with - Considered normal tests

**2. Type Filter Tests**
- Movies vs TV Shows filtering
- Why: These are primary navigation options and likely one of the first thing users interact with - Considered normal tests

**3. Year Range Filter Tests**
- Year from, Year to, and combined range filtering
- Why: Users often search for content from specific time periods, and testing the range adds complexity validation - Considered robust tests since its a year range and not a simple year selector

**4. Genre Filter Tests**
- Testing of all available genres
- Why: Users often search for content from specific genres - Considered robust tests since mulltiple genres can be selected

**5. Pagination Tests**
- Forward/backward navigation
- Page number validation
- Filter persistence across pages
- Why: Pagination is critical for browsing large result sets, and filter persistence is important for user experience - Considered robust tests

**6. Negative Test Cases**
- Direct URL access to category slugs (known issue)
- Last page pagination (known issue)
- Why: These test error handling and document known limitations - Considered robust tests

**7. API Health Check**
- Simple availability test
- Why: Quick validation that the site is accessible before running full browser tests - Normal test

The test case selection prioritizes general functionality over edge cases, which is appropriate for a quick prototype. These could be expanded for more edge cases easily.
Each test serves a specific purpose in validating either core functionality or known issues.

---

## Information about the test automation framework

**Core Framework**: Pytest

I chose Pytest for its simplicity, powerful fixture system, and excellent reporting capabilities.

**Libraries Used**:

- **selenium (4.15.2)**: Browser automation for interacting with the web application
- **pytest (7.4.3)**: Test framework and test runner
- **pytest-html (4.1.1)**: Generates clean HTML reports with test results
- **requests (2.31.0)**: HTTP requests for the API health check
- **webdriver-manager (4.0.1)**: Automatically manages ChromeDriver versions

---

## Explanation about how to run tests in your framework

The framework is designed to be intuitive to run with minimal setup.

**Basic Execution**:

The simplest way to run all tests is just `pytest` in the project root. This executes everything and generates reports.

**Targeted Execution**:

Using pytest markers, you can run specific test categories:
- `pytest -m normal` for normal validation 
- `pytest -m robust` for robustness validation
- `pytest -m filters` for all filtering tests
- `pytest -m pagination` for pagination tests
- `pytest -m negative` for negative tests
- `pytest -m api` for just the health check of the webpage

**Specific Execution**:

You can run individual files (`pytest tests/test_filters.py`) or even specific test classes or functions using pytest's selection syntax.

**Reports**:

After execution, an HTML report is automatically generated in `reports/report.html`. This can be opened in any browser and provides a clean summary with expandable sections for failures. Logs are saved to `logs/test_execution.log` for detailed debugging.

---

## Which test design techniques did you use?

**Equivalence Partitioning**

I grouped similar inputs together. For example, when testing categories, I don't need to test every possible way to access "Popular" - one test per category is sufficient since they all use the same underlying mechanism.

**Boundary Value Analysis**

This is applied primarily in year filtering. Testing boundary years (like 1900 for the minimum, 2024 for maximum) helps catch range validation issues.

**State Transition Testing**

The pagination tests verify state transitions (page 1 → page 2 → page 1) and that filters persist across these transitions. This validates that the application maintains state correctly.

**White Box Testing**

Based on the known issues mentioned in the assignment, I specifically created tests for scenarios likely to fail (direct URL access, last page pagination).

**Inspection Testing**

Before writing tests, I manually inspected the application to understand its behavior, particularly how its React Select components work and how filters interact. 

**Positive and Negative Testing**

Every feature has both positive tests (does it work correctly?) and consideration of negative scenarios (how does it handle invalid input or known issues?).

These techniques were chosen to provide good coverage while remaining practical for the implementation timeline.

---

## Which defects did you find?

During testing, I confirmed the two known issues mentioned in the assignment:

**Direct URL Access to Category Slugs (Confirmed)**

When attempting to access category pages directly via URL (e.g., `https://tmdb-discover.surge.sh/popular` or `.../trend`), the page does not load content correctly. This appears to be a client-side routing issue with the React application. The application expects users to navigate through the UI rather than deep-linking to specific categories/genres which complicated navigation (and testing!). This is a big issue since reloading the page even generates this problem.

**Last Page Pagination Issue (Confirmed)**

The pagination displays an extremely high last page number (53,533 in testing the first page that loads), and attempting to navigate to this page or other high page numbers does not work reliably. This suggests the API is returning a total count that doesn't match the actual available pages, or the pagination component isn't validating against actual data availability.

**Filters do not work correctly with the search bar**

If the user searches for a movie then all filtering options are not taken into account for the search and viceversa. Some of the selectors return to default state after a search.

**Special characters do not work correctly with the search bar**

If the user searches for a special character (!,&,?) in the search bar, the results may show unintended values or movies.

**Year Filters have normal cases do not work correctly**

Scenarios where the user selects invalid years (i.e. the lower year having a bigger value than the higher year) are covered but some cases do not function correctly i.e. if the user tries to select the same year (which should be possible) in both selectors.

---
