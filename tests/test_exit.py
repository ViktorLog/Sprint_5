import time
from selenium import webdriver

import locators


BASE_URL = "https://stellarburgers.education-services.ru/"
LOGIN_URL = "https://stellarburgers.education-services.ru/login"

EMAIL = "ivanov_996@gmail.com"
PASSWORD = "bsdrtybns676hj"

def test_logout_from_account():
    driver = webdriver.Chrome()
    driver.get(LOGIN_URL)
    inputs = driver.find_elements(*locators.LOGIN_FORM_INPUTS)
    inputs[0].send_keys(EMAIL)
    inputs[1].send_keys(PASSWORD)
    driver.find_element(*locators.LOGIN_BUTTON).click()
    time.sleep(1)
    driver.find_element(*locators.MAIN_PERSONAL_ACCOUNT_LINK).click()
    time.sleep(1)
    driver.find_element(*locators.ACCOUNT_LOGOUT_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == LOGIN_URL
    driver.quit()

test_logout_from_account()