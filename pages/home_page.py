from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class HomePage(BasePage):
    PATH = "/cs"

    BUY_BUTTON = (By.XPATH, "//header//a[normalize-space()='Koupit známku']")
    VIGNETTE_TILES = (By.CSS_SELECTOR, "main a[href*='jednoduchy-nakup?chargeTypeId=']")

    # Ověření platnosti známky
    VALIDITY_SECTION = (By.ID, "validity-section")
    PLATE_INPUT = (By.CSS_SELECTOR, "#validity-section [data-testid='form-licensePlate']")
    VALIDITY_SUBMIT = (By.CSS_SELECTOR, "[data-testid='btn-validity-check-submit']")

    # Přepínání jazyka
    LANG_TOGGLE = (By.CSS_SELECTOR, "[data-testid='lang-switcher-toggle']")

    def vignette_tiles(self):
        self.find(self.VIGNETTE_TILES)
        return self.driver.find_elements(*self.VIGNETTE_TILES)

    def click_buy(self):
        self.click(self.BUY_BUTTON)

    def submit_validity_check(self, plate=""):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
                                   self.find(self.VALIDITY_SECTION))
        if plate:
            self.type(self.PLATE_INPUT, plate)
        self.click(self.VALIDITY_SUBMIT)

    def plate_input_is_invalid(self):
        return self.find(self.PLATE_INPUT).get_attribute("aria-invalid") == "true"

    def switch_language(self, code):
        self.click(self.LANG_TOGGLE)
        self.click((By.CSS_SELECTOR, f"[data-testid='lang-option-{code}']"))
        self.wait.until(EC.url_contains(f"/{code}"))

    def page_language(self):
        return self.driver.find_element(By.TAG_NAME, "html").get_attribute("lang")
