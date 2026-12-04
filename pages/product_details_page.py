import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class ProductDetailsPage(BasePage):
    ITEM_DETAILS = (By.CSS_SELECTOR, ".inventory_details")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_details_name")
    ADD_BUTTON = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    BACK_BUTTON = (By.XPATH, "//button[@id='back-to-products']")

    @allure.step("Проверка отображения деталей продукта")
    def is_loaded(self):
        return super()._is_loaded(self.ITEM_DETAILS)

    @allure.step("Проверка открытия корректного товара")
    def is_current_product(self, name):
        current_name = self.find_elem(self.ITEM_NAME).text
        if current_name == name:
            return self
        raise AssertionError(f"Ожидалось открытие товара {name}, а открылся {current_name}")

    @allure.step("Добавление в корзину")
    def add_to_cart(self):
        self.click(self.ADD_BUTTON)
        return self

    @allure.step("Удаление из корзины")
    def remove_item(self):
        self.click(self.REMOVE_BUTTON)
        return self

    def dp_open_cart(self):
        from pages.cart_page import CartPage
        self.click(self.CART_LINK)
        return CartPage(self.driver).is_loaded()

    @allure.step("Получить количество товаров в корзине по бейджу")
    def cart_badge_count(self):
        return super()._cart_badge_count(self.CART_BADGE)

    @allure.step("Вернуться к каталогу")
    def back_to_inventory(self):
        from pages.product_page import ProductPage
        self.click(self.BACK_BUTTON)
        return ProductPage(self.driver).is_loaded()