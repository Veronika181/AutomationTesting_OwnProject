from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class PurchasePage(BasePage):
    """První krok jednoduchého nákupu: informace o vozidle.

    Testy nikdy nepokračují za tento krok, protože jde o produkční e-shop.
    """

    PATH = "/cs/jednoduchy-nakup"

    PLATE = (By.CSS_SELECTOR, "[data-testid='form-licensePlate']")
    PLATE_CONFIRM = (By.CSS_SELECTOR, "[data-testid='form-licensePlateConfirmation']")
    NEXT = (By.CSS_SELECTOR, "[data-testid='btn-wizard-next']")
    CANCEL = (By.CSS_SELECTOR, "[data-testid='btn-wizard-cancel']")
    STEPS = (By.CSS_SELECTOR, "nav[aria-label='Průvodce kroky'] [role='img']")

    def fill_plates(self, plate, confirmation):
        self.type(self.PLATE, plate)
        self.type(self.PLATE_CONFIRM, confirmation)

    def plate_value(self):
        return self.find(self.PLATE).get_attribute("value")

    def click_next(self):
        self.click(self.NEXT)

    def step_count(self):
        self.find(self.STEPS)
        return len(self.driver.find_elements(*self.STEPS))
