from locators.welcome import WelcomeLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class Welcome:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)
    
    def welcome_page(self):
        with allure.step('Welcome page'):
            self.wait.until(EC.presence_of_element_located(WelcomeLocators.welcome_page))

    def click_form_auth_link(self):
        with allure.step(f'Click form auth link'):
            self.wait.until(EC.element_to_be_clickable(WelcomeLocators.form_auth_link)).click()

    def check_welcome_page(self):
        status = self.wait.until(EC.presence_of_element_located(WelcomeLocators.welcome_page)).is_displayed()
        return status

    def check_redirect_login_page(self):
        status = self.wait.until(EC.presence_of_element_located(WelcomeLocators.login_page)).is_displayed()
        return status
