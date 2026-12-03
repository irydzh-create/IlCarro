import pytest
from selenium import webdriver


@pytest.fixture  # Создаём fixture для тестов
def driver():
    driver = webdriver.Chrome()  # Запускаем Chrome
    driver.implicitly_wait(10)  # Ожидаем элементы до 10 секунд
    driver.maximize_window()  # Разворачиваем окно браузера
    driver.get("https://icarro-v1.netlify.app/search?page=0&size=10")  # Открываем сайт

    yield driver  # Передаём браузер в тест

    driver.quit()  # Закрываем браузер после теста