import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

class Header(BasePage):
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    BURGER_MENU = (By.XPATH, "//button[@id='react-burger-menu-btn']")
    LOGOUT_LINK = (By.XPATH, "//a[@id='logout_sidebar_link']")

    def is_loaded(self):
        return super()._is_loaded(self.CART_LINK)

    @allure.step("Открыть корзину через шапку")
    def open_cart(self):
        self.click(self.CART_LINK)
        return CartPage(self.driver).is_loaded()

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)
        return LoginPage(self.driver).is_loaded()
