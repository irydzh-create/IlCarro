import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver


load_dotenv(Path(__file__).parent / ".env")


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window")


@pytest.fixture
def credentials():
    email = os.getenv("ILCARRO_EMAIL")
    password = os.getenv("ILCARRO_PASSWORD")
    if not email or not password:
        pytest.fail(
            "Set ILCARRO_EMAIL and ILCARRO_PASSWORD for a registered IlCarro user "
            "in .env or environment variables.",
            pytrace=False,
        )
    return email, password


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    browser = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(45)
    try:
        browser.get("https://icarro-v1.netlify.app/search?page=0&size=10")
        yield browser
    finally:
        browser.quit()