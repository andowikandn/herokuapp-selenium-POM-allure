from pages.home import Home
from pages.login import Login
from pages.welcome import Welcome
import allure
from time import sleep
import pytest
from tests.conftest import take_screenshot
    

input_invalid = [('xxtomsmithxx','xxPassword!xx'),
                 ('',''),
                 ('tomsmith', ''),
                 ('', 'SuperSecretPassword!')]
    
@pytest.mark.parametrize('username,password', input_invalid)
def test_02_login_failed(browser,username,password):
    welcome = Welcome(browser)
    login = Login(browser)
    home = Home(browser)

    welcome.welcome_page()
    welcome.click_form_auth_link()

    login.input_text_username(username)
    login.input_text_password(password)
    sleep(1)
    with allure.step(f'Invalid credentials'):
        take_screenshot(browser, 'input invalid credentials')

    login.click_login()
    sleep(1)
    with allure.step(f'Check login error message'):
        take_screenshot(browser, 'login error message')
        check_failed_login = login.check_failed_login()
        assert check_failed_login == True

    home.click_close_button()


def test_03_login_success(browser):
    welcome = Welcome(browser)
    login = Login(browser)
    home = Home(browser)

    welcome.welcome_page()
    welcome.click_form_auth_link()

    login.input_text_username('tomsmith')
    login.input_text_password('SuperSecretPassword!')
    sleep(1)
    with allure.step(f'Valid credentials'):
        take_screenshot(browser, 'input valid credentials')

    login.click_login()
    sleep(1)
    with allure.step(f'Check login success message'):
        take_screenshot(browser, 'login success message')
        check_success_login = login.check_success_login()
        assert check_success_login == True

    home.click_close_button()
    