import uuid

from pages.registration_page import RegistrationPage


VALID_NAME = "Iryna"
VALID_LAST_NAME = "Dzh"
VALID_EMAIL = "irydzh123456@gm.com"
VALID_PASSWORD = "Aa123456$"
INVALID_EMAIL = "irydzh123456gm.com"
INVALID_PASSWORD = "Ma1234"


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    registration_page.open_registration_form()
    registration_page.fill_name(VALID_NAME)
    registration_page.fill_last_name(VALID_LAST_NAME)
    registration_page.fill_email(f"irydzh_test_{random_suffix}@gm.com")
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.accept_terms()
    registration_page.submit_registration()

    assert registration_page.is_register() is True


def test_registration_with_wrong_email(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_form()
    registration_page.fill_name(VALID_NAME)
    registration_page.fill_last_name(VALID_LAST_NAME)
    registration_page.fill_email(INVALID_EMAIL)
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.accept_terms()

    assert registration_page.is_registration_button_enabled() is False


def test_registration_with_wrong_password(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    registration_page.open_registration_form()
    registration_page.fill_name(VALID_NAME)
    registration_page.fill_last_name(VALID_LAST_NAME)
    registration_page.fill_email(f"irydzh_test_{random_suffix}@gm.com")
    registration_page.fill_password(INVALID_PASSWORD)
    registration_page.accept_terms()
    registration_page.submit_registration()

    assert registration_page.get_alert_text() == "[object Object]"
    registration_page.accept_alert()


def test_registration_with_already_exist_user(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_form()
    registration_page.fill_name(VALID_NAME)
    registration_page.fill_last_name(VALID_LAST_NAME)
    registration_page.fill_email(VALID_EMAIL)
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.accept_terms()
    registration_page.submit_registration()

    assert registration_page.get_alert_text() == "User already exists"
    registration_page.accept_alert()