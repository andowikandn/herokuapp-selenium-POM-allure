from selenium.webdriver.common.by import By

class HomeLocators:
    login_success_message = (By.XPATH, '//div[@id="flash"]')
    logout_button = (By.CSS_SELECTOR, '.button')
    close_message_button = (By.CSS_SELECTOR, '.close')