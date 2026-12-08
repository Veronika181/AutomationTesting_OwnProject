"""Validace prvního kroku nákupu. Testy nikdy neodešlou platné údaje."""
import pytest

from pages.purchase_page import PurchasePage

FORMAT_ERROR = "Zadejte čísla a písmena, bez mezer, pomlček, diakritiky a speciálních znaků."


@pytest.fixture
def purchase(driver, base_url):
    return PurchasePage(driver, base_url).open()


def test_wizard_has_five_steps(purchase):
    assert purchase.heading() == "Informace o vozidle"
    assert purchase.step_count() == 5


def test_empty_plates_show_format_error(purchase):
    purchase.click_next()
    messages = purchase.form_messages()
    # Formulář může ukázat i další hlášky (např. k výběru státu), proto počítáme jen tu naši.
    assert messages.count(FORMAT_ERROR) == 2, messages


def test_different_plates_show_mismatch_error(purchase):
    # 1P35010 je ukázkový vzor, který e-shop sám zobrazuje v nápovědě.
    purchase.fill_plates("1P35010", "1P35011")
    purchase.click_next()
    assert "SPZ se neshodují." in purchase.form_messages()


@pytest.mark.parametrize("typed", ["1P-35 010", "1p35010", " 1P 35010 "])
def test_plate_input_is_normalized(purchase, typed):
    # Pole samo odstraní mezery a pomlčky a převede písmena na velká.
    # Záměrně neklikáme na Pokračovat: e-shop by SPZ hledal v registru vozidel.
    purchase.type(purchase.PLATE, typed)
    assert purchase.plate_value() == "1P35010"
