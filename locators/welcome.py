from selenium.webdriver.common.by import By

class WelcomeLocators:
    form_auth_link = (By.CSS_SELECTOR, '[href="/login"]')
    login_page = (By.XPATH, '//h2[.="Login Page"]')
    welcome_page = (By.XPATH, '//h1[@class="heading"]')
