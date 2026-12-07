from pages.home_page import HomePage


def test_empty_plate_shows_validation_error(driver, base_url):
    home = HomePage(driver, base_url).open()
    home.submit_validity_check()

    assert "Zadejte SPZ" in home.form_messages()
    assert home.plate_input_is_invalid()
