import allure
import pytest

from models.models import User
from pages.login_page import LoginPage

@allure.feature("Корзина")
@allure.title("Удаление товара из корзины")
@allure.description("Проверяем удаление товара из корзины")
@pytest.mark.basic
def test_add_product_and_go_to_card(browser):
    test_user = User(
        username="standard_user",
        password="secret_sauce",
    )
    login = (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .is_success_login()
    )
    login.add_item_to_cart("Sauce Labs Bolt T-Shirt")
    card = login.open_cart()
    card.remove_item("Sauce Labs Bolt T-Shirt")

@allure.title("Заход в корзину и возврат на страницу каталога")
@allure.description("Проверяем вход и выход из корзины")
@pytest.mark.basic
def test_go_to_card_and_back(browser):
    test_user = User(
        username="standard_user",
        password="secret_sauce",
    )
    login = (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .is_success_login()
    )
    card = login.open_cart()
    card.back_to_product_page()