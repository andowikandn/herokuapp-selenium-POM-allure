import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import os
from datetime import datetime
import allure

#======= running for all browser =========#
@pytest.fixture(params=['chrome', 'firefox', 'safari'])
def browser(request):
    driver = request.param

    if driver == 'chrome':
        options = ChromeOptions()
        options.add_argument('--incognito')
        # options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)
        driver.maximize_window()
    
    elif driver == 'firefox':
        options = FirefoxOptions()
        options.add_argument('-private')
        # options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
        options.add_argument("--headless")
        driver.maximize_window()

    elif driver == 'safari':
        driver = webdriver.Safari()

    else:
        raise ValueError(f'Browser {driver} not supported.')

    driver.get('https://the-internet.herokuapp.com/')
    driver.maximize_window()

    yield driver
    driver.quit()


screenshot_counter = 1
def take_screenshot(driver, name = 'screenshots'):
    global screenshot_counter
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    folder = 'screenshots'
    os.makedirs('screenshots', exist_ok=True)
    path = f'{folder}/{screenshot_counter}_{name}_{timestamp}.png'
    driver.save_screenshot(path)
    screenshot_counter += 1
    print(f'📸 Screenshot saved: {path}')

    with open(path, 'rb') as image_file:
        allure.attach(image_file.read(), name=f'{name}_{timestamp}', attachment_type=allure.attachment_type.PNG)
