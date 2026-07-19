# Playwright Test Automation Framework

## Project Architecture
```
playwright
└── .devcontainer              # Containerized dev environment 
    |              
    app
    ├── conf                    # Project configuration files
    ├── outputs                 # Raw results generated during test execution
    │   ├── allureResults       # Raw data generated for Allure reporting
    │   └── tests               # Test artifacts (screenshots, videos, Playwright traces on failure)
    ├── reports                 # Generated and formatted test reports (HTML, Allure report)
    ├── src
    │   ├── core                # Reusable cross-cutting building blocks 
    │   └── project             # Business logic specific to the application under test
    │       ├── locators        # UI element selectors/locators (centralized for easier maintenance)
    │       └── pages           # Page Objects: classes representing the application's pages/screens (POM pattern)
    └── tests
        └── e2e                 # End-to-end test scenarios 
```

## Running automated tests
```bash
pytest
```

## Viewing the test report for debugging

```bash
playwright show-trace --host 0.0.0.0 --port 8500 output/<test_name>/trace.zip 
```