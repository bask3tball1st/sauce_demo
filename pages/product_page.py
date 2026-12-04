import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage

class ProductPage(BasePage):
    PATH = "/inventory.html"

    INVENTORY_LIST = (By.CSS_SELECTOR, ".inventory_list")
    ITEM = (By.CSS_SELECTOR, ".inventory_item")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "select.product_sort_container")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    BURGER_MENU = (By.XPATH, "//button[@id='react-burger-menu-btn']")
    LOGOUT_LINK = (By.XPATH, "//a[@id='logout_sidebar_link']")

    @allure.step("Проверка отображения продуктов")
    def is_loaded(self):
        return super()._is_loaded(self.INVENTORY_LIST)

    @allure.step("Добавление товара в корзину")
    def add_item_to_cart(self, name):
        button_name = name.lower().replace(" ", "-")
        button = self._item_by_name(name).find_element(By.CSS_SELECTOR,
                                                       f"button[data-test='add-to-cart-{button_name}']")
        button.click()
        return self

    @allure.step("Удаление товара из корзины")
    def remove_item_from_cart(self, name):
        button_name = name.lower().replace(" ", "-")
        button = self._item_by_name(name).find_element(By.CSS_SELECTOR,
            f"button[data-test='remove-{button_name}']")
        button.click()
        return self

    @allure.step("Получить количество товаров в корзине по бейджу")
    def cart_badge_count(self):
        return super()._cart_badge_count(self.CART_BADGE)

    @allure.step("Открытие конкретного товара")
    def open_item_details(self, name: str):
        from pages.product_details_page import ProductDetailsPage
        self._item_by_name(name).find_element(*self.ITEM_NAME).click()
        return ProductDetailsPage(self.driver).is_loaded()

    @allure.step("Сортировка по {option_value}")
    def sort_by(self, option_value):
        Select(self.find_elem(self.SORT_DROPDOWN)).select_by_value(option_value)
        return self

    @allure.step("Открытие корзины")
    def open_cart(self):
        from pages.cart_page import CartPage
        self.click(self.CART_LINK)
        return CartPage(self.driver).is_loaded()

    @allure.step("Выход из акаунта")
    def logout(self):
        from pages.login_page import LoginPage
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)
        return LoginPage(self.driver).is_loaded()

    def _item_by_name(self, name):
        for element in self.find_elems(self.ITEM):
            if element.find_element(*self.ITEM_NAME).text == name:
                return element
        raise AssertionError(f"Товар '{name}' не найден в каталоге")