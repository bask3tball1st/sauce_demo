from selenium.webdriver.support.ui import WebDriverWait
from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    BASE_URL = "https://www.saucedemo.com"
    PATH = ""
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def load(self):
        self.driver.get(self.BASE_URL + self.PATH)
        return self

    def _is_loaded(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return self
        except TimeoutException as err:
            raise AssertionError(f"Page not loaded: {err}")

    def is_visible(self, locator, timeout = 2):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def find_elem(self, locator):
        return self.driver.find_element(*locator)

    def find_elems(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def type_text(self, locator, text: str):
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(text)
        return field

    def _cart_badge_count(self, locator):
        if self.is_visible(locator):
            return int(self.get_text(locator))
        return 0