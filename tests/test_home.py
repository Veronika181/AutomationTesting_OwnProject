import pytest

from pages.home_page import HomePage


@pytest.fixture
def home(driver, base_url):
    return HomePage(driver, base_url).open()


def test_home_page_loads(home):
    assert "eDalnice" in home.title()
    assert home.heading() == "Elektronická dálniční známka"


def test_four_vignette_types_are_offered(home):
    assert len(home.vignette_tiles()) == 4


def test_buy_button_opens_purchase(home):
    home.click_buy()
    home.wait.until(lambda d: "/cs/jednoduchy-nakup" in d.current_url)
    assert home.heading() == "Informace o vozidle"


@pytest.mark.parametrize("path, expected_heading", [
    ("/cs/kontakty", "Kontakty"),
    ("/cs/kde-plati", "Mapa zpoplatněných úseků"),
    ("/cs/otazky-a-odpovedi", "Otázky a odpovědi"),
])
def test_info_pages_load(driver, base_url, path, expected_heading):
    page = HomePage(driver, base_url).open(path)
    assert expected_heading in page.heading()
