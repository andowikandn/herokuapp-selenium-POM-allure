from locators.home import HomeLocators
from locators.login import LoginLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class Home:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def click_close_button(self):
        with allure.step(f'Click close flash message'):
            self.wait.until(EC.element_to_be_clickable(HomeLocators.close_message_button)).click()

    def click_logout_button(self):
        with allure.step(f'Click logout button'):
            self.wait.until(EC.element_to_be_clickable(HomeLocators.logout_button)).click()

    def check_success_logout(self):
        status = self.wait.until(EC.presence_of_element_located(LoginLocators.success_logout_message)).is_displayed()
        return status