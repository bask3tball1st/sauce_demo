import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class CartPage(BasePage):
    PATH = "/cart.html"

    CART_LIST = (By.CSS_SELECTOR, ".cart_list")
    CART_ITEM = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    BACK_BUTTON = (By.XPATH, "//button[@id='continue-shopping']")

    @allure.step("Проверка открытия корзины")
    def is_loaded(self):
        return super()._is_loaded(self.CART_LIST)

    @allure.step("Удаление товара из корзины")
    def remove_item(self, name):
        for element in self.find_elems(self.CART_ITEM):
            if element.find_element(*self.ITEM_NAME).text == name:
                element.find_element(*self.REMOVE_BUTTON).click()
                return self
        raise AssertionError(f"Товара '{name}' нет в корзине")

    @allure.step("Проверка конкретного товара в корзине")
    def is_current_product_in_card(self, name):
        current_name = self.find_elem(self.ITEM_NAME).text
        if current_name == name:
            return self
        raise AssertionError(f"Ожидался товар {name}, а оказался {current_name}")

    @allure.step("Возврат к каталогу продуктов")
    def back_to_product_page(self):
        from pages.product_page import ProductPage
        self.click(self.BACK_BUTTON)
        return ProductPage(self.driver).is_loaded()

    def cart_badge_count(self):
        return super()._cart_badge_count(self.CART_BADGE)