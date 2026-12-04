import allure
import pytest

from models.models import User
from pages.login_page import LoginPage

@allure.feature("Детали продукта")
@allure.title("Добавление и удаление товара в корзину со страницы продукта")
@allure.description("Проверяем добавление/удаление товара в/из корзину(ы) и изменения счетчика корзины")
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
    item_details = login.open_item_details("Sauce Labs Bolt T-Shirt")
    item_details.is_current_product("Sauce Labs Bolt T-Shirt")
    assert item_details.pd_cart_badge_count() == 0
    item_details.add_to_cart()
    assert item_details.pd_cart_badge_count() == 1
    item_details.remove_item()
    assert item_details.pd_cart_badge_count() == 0

@allure.title("Добавление товара в корзину со страницы продукта и возврат к каталогу")
@allure.description("Проверяем добавление товара в корзину и выход из корзины")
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
    item_details = login.open_item_details("Sauce Labs Bolt T-Shirt")
    item_details.is_current_product("Sauce Labs Bolt T-Shirt")
    assert item_details.cart_badge_count() == 0
    item_details.add_to_cart()
    assert item_details.cart_badge_count() == 1
    inventory = item_details.back_to_inventory()
    assert inventory.cart_badge_count() == 1

@allure.title("Добавление товара в корзину со страницы продукта и заход в корзину")
@allure.description("Проверяем добавление товара в корзину и заход в корзину")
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
    item_details = login.open_item_details("Sauce Labs Bolt T-Shirt")
    item_details.is_current_product("Sauce Labs Bolt T-Shirt")
    item_details.add_to_cart()
    card = item_details.dp_open_cart()
    card.is_current_product_in_card("Sauce Labs Bolt T-Shirt")