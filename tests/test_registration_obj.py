import uuid

from models.user import User
from pages.registration_page import RegistrationPage


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    user = User(
        "Iryna",
        "Dzh",
        f"irydzh_test_{random_suffix}@gm.com",
        "Aa123456$"
    )

    registration_page.open_registration_form()
    registration_page.fill_name(user.name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.accept_terms()
    registration_page.submit_registration()

    assert registration_page.is_register() is True


def test_registration_with_invalid_email(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "Iryna",
        "Dzh",
        "irydzh_testgm.com",
        "Aa123456$"
    )

    registration_page.open_registration_form()
    registration_page.fill_name(user.name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.accept_terms()

    assert registration_page.is_registration_button_enabled() is False


def test_registration_with_invalid_password(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    user = User(
        "Iryna",
        "Dzh",
        f"irydzh_test_{random_suffix}@gm.com",
        "Ma1234"
    )

    registration_page.open_registration_form()
    registration_page.fill_name(user.name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.accept_terms()
    registration_page.submit_registration()

    assert registration_page.get_alert_text() == "[object Object]"
    registration_page.accept_alert()


def test_registration_with_already_existed_user(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "Iryna",
        "Dzh",
        "irydzh123456@gm.com",
        "Aa123456$"
    )

    registration_page.open_registration_form()
    registration_page.fill_name(user.name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.accept_terms()
    registration_page.submit_registration()

    assert registration_page.get_alert_text() == "User already exists"
    registration_page.accept_alert()