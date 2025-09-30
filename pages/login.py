from locators.login import LoginLocators
from locators.home import HomeLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class Login:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def input_text_username(self, username):
        with allure.step(f'Input username with {username}'):
            self.wait.until(EC.presence_of_element_located(LoginLocators.username_input)).send_keys(username)

    def clear_username(self):
        self.wait.until(EC.presence_of_element_located(LoginLocators.username_input)).clear()
        
    def input_text_password(self, password):
        with allure.step(f'Input password with {password}'):
            self.wait.until(EC.presence_of_element_located(LoginLocators.password_input)).send_keys(password)

    def clear_password(self):
        self.wait.until(EC.presence_of_element_located(LoginLocators.password_input)).clear()

    def click_login(self):
        with allure.step(f'Click login button'):
            self.wait.until(EC.element_to_be_clickable(LoginLocators.login_button)).click()

    def check_success_login(self):
        status = self.wait.until(EC.presence_of_element_located(HomeLocators.login_success_message)).is_displayed()
        return status
    
    def check_failed_login(self):
        status = self.wait.until(EC.presence_of_element_located(LoginLocators.error_message)).is_displayed()
        return status
