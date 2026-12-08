# Selenium + pytest tests for eDálnice

[![Tests](https://github.com/Veronika181/AutomationTesting_OwnProject/actions/workflows/tests.yml/badge.svg)](https://github.com/Veronika181/AutomationTesting_OwnProject/actions/workflows/tests.yml)

Automated UI tests for [edalnice.gov.cz](https://edalnice.gov.cz), the official Czech e-shop for electronic motorway vignettes. Written in Python with Selenium WebDriver and pytest, using the Page Object Model.

## What is tested

| File | Scenarios |
|---|---|
| `tests/test_home.py` | Home page loads, four vignette types are offered, "Buy" opens the purchase wizard, info pages (contacts, map, FAQ) load |
| `tests/test_validity.py` | Validity check with an empty licence plate shows a validation error |
| `tests/test_language.py` | Switching the site to English, German and Polish |
| `tests/test_purchase_form.py` | Purchase wizard has 5 steps, empty and mismatched plates show errors, the plate field strips spaces and dashes and uppercases letters |

**The tests are read-only.** The site is a production government e-shop, so the tests never go past the first step of the purchase. They never submit a real licence plate either, because the shop would look it up in the vehicle registry.

## Project structure

```
conftest.py          # driver fixture, CLI options, screenshot on failure
pages/
  base_page.py       # explicit waits, clicking, cookie banner
  home_page.py       # home page, validity check, language switcher
  purchase_page.py   # first step of the purchase wizard
tests/               # test_*.py files collected by pytest
```

Design choices:

- **Page Object Model.** Locators live in page classes, tests read like scenarios.
- **Stable locators.** `data-testid` attributes and visible text, no absolute XPaths.
- **Explicit waits only.** No `time.sleep`, no implicit waits.
- **Independent tests.** Every test gets a fresh browser through a pytest fixture.
- **Screenshot on failure,** saved to `reports/`.

## Running the tests

Requires Python 3.10+ and Chrome or Firefox. Selenium Manager downloads the browser driver automatically.

```
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

pytest                                   # headless Chrome
pytest --headed                          # show the browser window
pytest --browser-name firefox            # run in Firefox
pytest --html=reports/report.html        # HTML report
```

## Continuous integration

GitHub Actions runs the suite in headless Chrome and Firefox on every push and pull request, and every Monday to catch changes on the live site. The HTML report of each run is attached as an artifact.

## Author

Veronika Ondrušová · [LinkedIn](https://www.linkedin.com/in/veronika-ondrusova/)
