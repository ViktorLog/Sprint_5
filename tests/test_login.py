from selenium import webdriver

from locators import Locators

from url import Url

EMAIL = "ivanov_996@gmail.com"
PASSWORD = "bsdrtybns676hj"

class TestLogin:

    def test_login_from_main_page_login_button(self):
        driver = webdriver.Chrome()
        driver.get(Url.BASE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.MAIN_LOGIN_ACCOUNT_BUTTON).click()
        inputs = driver.find_elements(*Locators.LOGIN_FORM_INPUTS)
        inputs[0].send_keys(EMAIL)
        inputs[1].send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        assert driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).is_displayed()
        driver.quit()

    def test_login_from_personal_account_button(self):
        driver = webdriver.Chrome()
        driver.get(Url.BASE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).click()
        inputs = driver.find_elements(*Locators.LOGIN_FORM_INPUTS)
        inputs[0].send_keys(EMAIL)
        inputs[1].send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        assert driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).is_displayed()
        driver.quit()

    def test_login_from_registration_form(self):
        driver = webdriver.Chrome()
        driver.get(Url.REGISTER_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.REGISTER_LOGIN_LINK).click()
        inputs = driver.find_elements(*Locators.LOGIN_FORM_INPUTS)
        inputs[0].send_keys(EMAIL)
        inputs[1].send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        assert driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).is_displayed()
        driver.quit()

    def test_login_from_forgot_password_form(self):
        driver = webdriver.Chrome()
        driver.get(Url.FORGOT_PASSWORD_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.FORGOT_PASSWORD_LOGIN_LINK).click()
        inputs = driver.find_elements(*Locators.LOGIN_FORM_INPUTS)
        inputs[0].send_keys(EMAIL)
        inputs[1].send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        assert driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).is_displayed()
        driver.quit()
