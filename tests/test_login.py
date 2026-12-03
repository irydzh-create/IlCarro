from pages.login_page import LoginPage


def test_login_success(credentials, driver):
    email, password = credentials
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(email)
    login_page.fill_password(password)
    login_page.submit_login()

    assert login_page.is_logged_in() is True, "Sign out button is not visible after login"