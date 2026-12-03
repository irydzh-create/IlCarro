from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    # Локаторы формы входа и кнопки выхода.
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, ".header a[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BTN = (By.CSS_SELECTOR, "form button[type='submit']")
    # В задании — Sign out; на текущей версии IlCarro — Log out.
    SIGN_OUT_BTN = (
        By.XPATH,
        "//button[normalize-space()='Sign out' or normalize-space()='Log out']",
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Действия пользователя на форме входа.
    def open_login_form(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_NAV_LINK)).click()
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))

    def fill_email(self, email):
        email_input = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        email_input.clear()
        email_input.send_keys(email)

    def fill_password(self, password):
        password_input = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        password_input.clear()
        password_input.send_keys(password)

    def submit_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN)).click()

    # Ждём, пока кнопка выхода станет видимой после входа.
    def is_logged_in(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.SIGN_OUT_BTN))
            return True
        except TimeoutException:
            return False