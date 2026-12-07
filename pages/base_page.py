from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Společné akce pro všechny stránky: navigace, čekání a cookies lišta."""

    PATH = "/cs"
    COOKIES_DECLINE = (By.XPATH, "//button[normalize-space()='Odmítnout']")
    HEADING = (By.TAG_NAME, "h1")

    def __init__(self, driver, base_url, timeout=15):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path=None):
        self.driver.get(self.base_url + (path or self.PATH))
        self.decline_cookies()
        return self

    def decline_cookies(self):
        """Odmítne nepovinné cookies, pokud se lišta zobrazí."""
        try:
            WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.COOKIES_DECLINE)).click()
            self.wait.until(EC.invisibility_of_element_located(self.COOKIES_DECLINE))
        except Exception:
            pass  # lišta se nezobrazila (např. už byla odmítnuta)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        # Posune prvek doprostřed okna, aby ho nepřekrývala hlavička ani patička.
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", element)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def heading(self):
        return self.find(self.HEADING).text

    def title(self):
        return self.driver.title

    def form_messages(self):
        """Texty chybových hlášek formuláře, jakmile se nějaká zobrazí."""
        locator = (By.CSS_SELECTOR, "main form [data-slot='form-message']")
        self.wait.until(EC.visibility_of_element_located(locator))
        return [e.text for e in self.driver.find_elements(*locator) if e.text]
