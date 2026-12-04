# Selenium UI Automation Framework

## Project Overview

A Python-based UI automation framework for testing the
SauceDemo e-commerce application using Selenium WebDriver
and Pytest.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Git and GitHub
- CSV test data

## Test Coverage

- Valid and invalid login
- Locked-out user validation
- Data-driven login testing
- Product inventory validation
- Shopping cart functionality
- Checkout workflows
- Checkout form validation
- Product sorting by name and price

## Framework Features

- Page Object Model (POM)
- Reusable Pytest fixtures
- Explicit waits
- Parameterized testing
- CSV-driven test cases
- Chrome and Brave browser support
- Headless browser execution
- Automatic screenshots on test failures
- Execution logging
- Smoke test markers

## Project Structure

- pages/ - Page Object Model classes
- tests/ - Automated UI tests and test data
- Utils/ - Logging utilities
- conftest.py - Shared fixtures and browser configuration
- pytest.ini - Pytest configuration
- requirements.txt - Project dependencies

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Tests

Run the complete test suite:

```bash
python -m pytest
```

Run smoke tests only:

```bash
python -m pytest -m smoke
```

Run tests using Brave on Windows:

```bash
python -m pytest --browser=brave
```

## Test Results

17 automated test cases successfully verified locally.

## Application Under Test

https://www.saucedemo.com/

SauceDemo is a demonstration e-commerce application
designed for software testing practice.
