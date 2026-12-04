import allure
import pytest

from models.models import User
from pages.login_page import LoginPage

@allure.feature("Авторизация")
@allure.title("Успешный вход с валидными учетными данными")
@allure.description("Проверяем аутентификацию с корректным лоигном и паролем")
@pytest.mark.basic
def test_success_login(browser):
    test_user = User(
        username = "standard_user",
        password = "secret_sauce",
    )
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .is_success_login()
    )

@allure.title("Заблокированный пользователь получает ошибку 'locked out'")
@allure.description("Проверяем аутентификацию с заблокированным пользователем")
@pytest.mark.regression
def test_login_by_locked_user(browser):
    test_user = User(
        username="locked_out_user",
        password="secret_sauce",
    )
    error = "Epic sadface: Sorry, this user has been locked out."
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .text_error(error)
    )

@allure.title("Пустые поля — сообщение 'required'")
@allure.description("Проверяем аутентификацию с пустым полем пароля")
@pytest.mark.regression
def test_login_without_password(browser):
    test_user = User(
        username="standard_user",
        password="",
    )
    error = "Epic sadface: Password is required"
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .text_error(error)
    )

@allure.title("Неуспешный вход с неправильным паролем")
@allure.description("Проверяем аутентификацию с некорректным паролем")
@pytest.mark.regression
def test_login_with_wrong_password(browser):
    test_user = User(
        username="standard_user",
        password="secret_sauceee",
    )
    error = "Epic sadface: Username and password do not match any user in this service"
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .text_error(error)
    )

@allure.title("Пустые поля — сообщение 'required'")
@allure.description("Проверяем аутентификацию с пустым полем логина")
@pytest.mark.regression
def test_login_without_username(browser):
    test_user = User(
        username="",
        password="secret_sauce",
    )
    error = "Epic sadface: Username is required"
    (
        LoginPage(browser)
        .load()
        .is_loaded()
        .enter_username(test_user.username)
        .enter_password(test_user.password)
        .click_login()
        .text_error(error)
    )