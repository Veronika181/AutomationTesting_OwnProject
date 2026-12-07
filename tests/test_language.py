import pytest

from pages.home_page import HomePage


@pytest.mark.parametrize("code, heading", [
    ("en", "About the Electronic Vignette"),
    ("de", None),
    ("pl", None),
])
def test_switch_language(driver, base_url, code, heading):
    home = HomePage(driver, base_url).open()
    home.switch_language(code)

    assert home.page_language() == code
    if heading:
        assert home.heading() == heading
