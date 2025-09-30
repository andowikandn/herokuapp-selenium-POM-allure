from pages.home import Home
from pages.login import Login
from pages.welcome import Welcome
import allure
from time import sleep
from tests.conftest import take_screenshot

def test_04_end_to_end(browser):
    welcome = Welcome(browser)
    login = Login(browser)
    home = Home(browser)

    welcome.welcome_page()
    welcome.click_form_auth_link()

    login.input_text_username('tomsmith')
    login.input_text_password('SuperSecretPassword!')

    login.click_login()

    home.click_logout_button()
    sleep(1)
    with allure.step(f'Check logout success message'):
        take_screenshot(browser, 'logout success message')
        check_success_logout = home.check_success_logout()
        assert check_success_logout == True

    home.click_close_button()