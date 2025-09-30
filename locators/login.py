from selenium.webdriver.common.by import By

class LoginLocators:
    username_input = (By.ID, 'username')
    password_input = (By.ID, 'password')
    login_button = (By.XPATH, '//button[@type="submit"]')
    success_message = (By.XPATH, '//div[@class="flash success"]')
    error_message = (By.XPATH, '//div[@class="flash error"]')
    success_logout_message = (By.XPATH, '//div[@id="flash"]')
    