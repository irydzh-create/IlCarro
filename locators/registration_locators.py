from selenium.webdriver.common.by import By

URL = "https://icarro-v1.netlify.app/"

# Sign up link
sign_up = (By.CSS_SELECTOR, ".navigation-link[href='/register']")

# Registration confirmation button
registration_ok_button = (By.XPATH, "//div[@role='dialog']//button[text()='OK']")

# Logout button
logout_button = (By.CSS_SELECTOR, "button.navigation-link.linklike")