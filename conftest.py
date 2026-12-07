from pathlib import Path

import pytest
from selenium import webdriver

BASE_URL = "https://edalnice.gov.cz"
REPORTS_DIR = Path(__file__).parent / "reports"


def pytest_addoption(parser):
    parser.addoption("--browser-name", default="chrome", choices=["chrome", "firefox"],
                     help="Prohlížeč, ve kterém testy poběží")
    parser.addoption("--headed", action="store_true",
                     help="Zobrazit okno prohlížeče (výchozí je headless)")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser-name")
    headed = request.config.getoption("--headed")

    # Selenium Manager si ovladač prohlížeče stáhne sám, není potřeba chromedriver.exe.
    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if not headed:
            options.add_argument("-headless")
        drv = webdriver.Firefox(options=options)
    else:
        options = webdriver.ChromeOptions()
        if not headed:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1366,900")
        drv = webdriver.Chrome(options=options)

    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Při selhání testu uloží screenshot do složky reports/."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            REPORTS_DIR.mkdir(exist_ok=True)
            drv.save_screenshot(str(REPORTS_DIR / f"{item.name}.png"))
