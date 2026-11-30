import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.product_page import ProductPage


class ProductDetailsPage(BasePage):
    ITEM_DETAILS = (By.CSS_SELECTOR, ".inventory_details")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_details_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_details_price")
    ADD_BUTTON = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    BACK_BUTTON = (By.XPATH, "//button[@id='back-to-products']")

    @allure.step("Проверка отображения деталей продукта")
    def is_loaded(self):
        return super()._is_loaded(self.ITEM_DETAILS)

    def name(self):
        return self.get_text(self.ITEM_NAME)

    def price(self):
        return float(self.get_text(self.ITEM_PRICE).replace("$", ""))

    def add_to_cart(self):
        self.click(self.ADD_BUTTON)
        return self

    def remove_item_from_cart(self, name):
        self.click(self.REMOVE_BUTTON)
        return self

    def cart_badge_count(self):
        return int(self.get_text(self.CART_BADGE)) if BasePage._is_loaded(self.CART_BADGE) else 0

    def back_to_inventory(self):
        self.click(self.BACK_BUTTON)
        return ProductPage(self.driver).is_loaded()