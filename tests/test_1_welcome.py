from pages.welcome import Welcome
import allure
from time import sleep
from tests.conftest import take_screenshot


def test_01_redirect_to_login(browser):
    welcome = Welcome(browser)

    welcome.welcome_page()
    sleep(1)
    with allure.step(f'Check welcome form auth link'):
        take_screenshot(browser, 'welcome page herokuapp')
        check_welcome_page = welcome.check_welcome_page()
        assert check_welcome_page == True

    welcome.click_form_auth_link()
    sleep(1)
    with allure.step(f'Check form auth link'):
        take_screenshot(browser, 'redirect to login page')
        check_redirect_login_page = welcome.check_redirect_login_page()
        assert check_redirect_login_page == True