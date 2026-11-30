import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_pages import CheckoutInfoPage


class CartPage(BasePage):
    PATH = "/cart.html"

    CART_LIST = (By.CSS_SELECTOR, ".cart_list")
    CART_ITEM = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def is_loaded(self):
        return super()._is_loaded(self.CART_LIST)

    def items(self) -> list:
        return [
            {
                "name": e.find_elem(*self.ITEM_NAME).text,
                "price": e.find_elem(*self.ITEM_PRICE).text,
            }
            for e in self.find_elems(self.CART_ITEM)
        ]

    def remove_item(self, name: str):
        for element in self.find_elems(self.CART_ITEM):
            if element.find_elem(*self.ITEM_NAME).text == name:
                element.find_elem(*self.REMOVE_BUTTON).click()
                return self
        raise AssertionError(f"Товара '{name}' нет в корзине")

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutInfoPage(self.driver).is_loaded()
