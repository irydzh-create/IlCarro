from selenium.webdriver.common.by import By

URL = "https://icarro-v1.netlify.app/search?page=0&size=10"

# 1. Log in link
login_link = (By.CSS_SELECTOR, ".header a[href='/login']")

# 2. Email input
email_input = (By.NAME, "username")

# 3. Password input
password_input = (By.XPATH, "//input[@name='password']")

# 4. Login button
login_button = (By.CSS_SELECTOR, "button[type='submit']")

# 5. Success dialog OK link
success_ok_link = (By.XPATH, "//div[@role='dialog']//a[text()='OK']")

# 6. Logout button
logout_button = (By.CSS_SELECTOR, "button.navigation-link.linklike")

# 7. Error dialog OK button
error_ok_button = (By.XPATH, "//div[@role='dialog']//button[text()='OK']")