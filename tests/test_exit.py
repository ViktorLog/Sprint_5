from selenium import webdriver

from locators import Locators

from url import Url

EMAIL = "ivanov_996@gmail.com"
PASSWORD = "bsdrtybns676hj"

class TestExit:

    def test_logout_from_account(self):
        driver = webdriver.Chrome()
        driver.get(Url.LOGIN_URL)
        inputs = driver.find_elements(*Locators.LOGIN_FORM_INPUTS)
        inputs[0].send_keys(EMAIL)
        inputs[1].send_keys(PASSWORD)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).click()
        driver.find_element(*Locators.ACCOUNT_LOGOUT_BUTTON).click()
        assert driver.find_element(*Locators.LOGIN_BUTTON).is_displayed()
        driver.quit()
