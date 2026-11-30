import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.product_page import ProductPage

class LoginPage(BasePage):
    PATH = "/"

    USERNAME_INPUT = (By.XPATH, "//input[@id='user-name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    LOGIN_BUTTON = (By.XPATH, "//input[@id='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    INVENTORY_CONT = (By.XPATH, "//div[@id='inventory_container']")

    def is_loaded(self):
        return super()._is_loaded(self.LOGIN_BUTTON)

    @allure.step("Ввод логина")
    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)
        return self

    @allure.step("Ввод пароля")
    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    @allure.step("Авторизация на сайте")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        return ProductPage(self.driver) if self._is_loaded_inventory() else self

    @allure.step("Текст ошибки при авторизации")
    def text_error(self):
        return self.get_text(self.ERROR_MESSAGE)

    def _is_loaded_inventory(self):
        return super()._is_loaded(self.INVENTORY_CONT)