from selenium.common.exceptions import TimeoutException  # Ошибка ожидания
from selenium.webdriver.common.by import By  # Способы поиска элементов
from selenium.webdriver.support import expected_conditions as EC  # Условия ожидания
from selenium.webdriver.support.ui import WebDriverWait  # Явное ожидание


class LoginPage:
    # Locators
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, ".header a[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BTN = (By.CSS_SELECTOR, "form button[type='submit']")

    SIGN_OUT_BTN = (
        By.XPATH,
        "//button[normalize-space()='Sign out' or normalize-space()='Log out']"
    )

    # Новые локаторы окна ошибки
    ERROR_MESSAGE = (
        By.XPATH,
        "//div[@role='dialog']//*[contains(text(), 'Login or Password incorrect')]"
    )

    ERROR_OK_BTN = (
        By.XPATH,
        "//div[@role='dialog']//button[text()='OK']"
    )

    def __init__(self, driver, timeout=20):
        self.driver = driver  # Сохраняем браузер
        self.wait = WebDriverWait(driver, timeout)  # Создаём ожидание

    def open_login_form(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_NAV_LINK)
        ).click()  # Открываем форму входа

        self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )  # Ожидаем появления поля email

    def fill_email(self, email):
        email_input = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )  # Находим поле email

        email_input.clear()  # Очищаем поле
        email_input.send_keys(email)  # Вводим email

    def fill_password(self, password):
        password_input = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )  # Находим поле password

        password_input.clear()  # Очищаем поле
        password_input.send_keys(password)  # Вводим пароль

    def submit_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BTN)
        ).click()  # Нажимаем кнопку входа

    def is_logged_in(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.SIGN_OUT_BTN)
            )  # Ожидаем кнопку выхода

            return True  # Пользователь авторизован

        except TimeoutException:
            return False  # Кнопка выхода не появилась

    def get_alert_text(self):
        alert = self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )  # Ожидаем появления сообщения об ошибке

        return alert.text.strip('"')  # Возвращаем текст без внешних кавычек

    def accept_alert(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ERROR_OK_BTN)
        ).click()  # Закрываем окно ошибки

    def is_login_button_enabled(self):
        return self.driver.find_element(*self.LOGIN_BTN).is_enabled()