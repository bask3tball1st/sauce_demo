import allure
import pytest

from models.models import User
from pages.login_page import LoginPage

@allure.feature("Каталог")
@allure.title("Сортировка каталога по цене")
@allure.description("Проверяем сортировку товаров по цене")
@pytest.mark.regression
def test_sort_by_price(browser):
    test_user = User(
        username="standard_user",
        password="secret_sauce",
    )
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .is_success_login()
        .sort_by("lohi")
        .sort_by("hilo")
    )

@allure.title("Добавление товара в корзину")
@allure.description("Проверяем добавление товара в корзину и изменения счетчика корзины")
@pytest.mark.basic
def test_add_product_to_card(browser):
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
    assert login.cart_badge_count() == 0
    login.add_item_to_cart("Sauce Labs Bike Light")
    assert login.cart_badge_count() == 1

@allure.title("Добавление и удаление товара без захода в корзину")
@allure.description("Проверяем добавление/удаление товара в корзину и изменения счетчика корзины")
@pytest.mark.basic
def test_add_remove_product_to_card(browser):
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
    assert login.cart_badge_count() == 0
    login.add_item_to_cart("Sauce Labs Bike Light")
    assert login.cart_badge_count() == 1
    login.remove_item_from_cart("Sauce Labs Bike Light")
    assert login.cart_badge_count() == 0

@allure.title("Логаут из бургер меню")
@allure.description("Проверяем логаут через бургер меню")
@pytest.mark.regression
def test_burger_menu_logout(browser):
    test_user = User(
        username="standard_user",
        password="secret_sauce",
    )
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .is_success_login()
        .logout()
    )