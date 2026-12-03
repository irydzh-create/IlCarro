from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException


class RegistrationPage:
    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR, ".navigation-link[href='/register']")
    NAME_INPUT = (By.CSS_SELECTOR, "input[name='firstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='lastName']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    TERMS_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    REGISTRATION_BTN = (By.CSS_SELECTOR, "form button[type='submit']")
    SIGN_OUT_BTN = (By.CSS_SELECTOR, "button.navigation-link.linklike")

    ERROR_MESSAGE = (By.XPATH, "//div[@role='dialog']//p")

    ERROR_OK_BTN = (By.XPATH, "//div[@role='dialog']//button[text()='OK']")

    def __init__(self, driver):
        self.driver = driver

    def open_registration_form(self):
        self.driver.find_element(*self.REGISTRATION_NAV_LINK).click()

    def fill_name(self, name):
        self.driver.find_element(*self.NAME_INPUT).clear()
        self.driver.find_element(*self.NAME_INPUT).send_keys(name)

    def fill_last_name(self, last_name):
        self.driver.find_element(*self.LAST_NAME_INPUT).clear()
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)

    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def accept_terms(self):
        self.driver.find_element(*self.TERMS_CHECKBOX).click()

    def submit_registration(self):
        self.driver.find_element(*self.REGISTRATION_BTN).click()

    def is_register(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutException:
            return False

    def get_alert_text(self):
        alert = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.ERROR_MESSAGE)
        )

        return alert.text.strip('"')

    def accept_alert(self):
        self.driver.find_element(*self.ERROR_OK_BTN).click()

    def is_registration_button_enabled(self):
        return self.driver.find_element(*self.REGISTRATION_BTN).is_enabled()