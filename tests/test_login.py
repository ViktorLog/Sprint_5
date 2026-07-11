import time
from selenium import webdriver

import locators

BASE_URL = "https://stellarburgers.education-services.ru/"
LOGIN_URL = "https://stellarburgers.education-services.ru/login"
REGISTER_URL = "https://stellarburgers.education-services.ru/register"
FORGOT_PASSWORD_URL = "https://stellarburgers.education-services.ru/forgot-password"

EMAIL = "ivanov_996@gmail.com"
PASSWORD = "bsdrtybns676hj"

def test_login_from_main_page_login_button():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.find_element(*locators.MAIN_LOGIN_ACCOUNT_BUTTON).click()
    time.sleep(1)
    inputs = driver.find_elements(*locators.LOGIN_FORM_INPUTS)
    inputs[0].send_keys(EMAIL)
    inputs[1].send_keys(PASSWORD)
    time.sleep(1)
    driver.find_element(*locators.LOGIN_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == BASE_URL
    driver.quit()

test_login_from_main_page_login_button()

def test_login_from_personal_account_button():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.find_element(*locators.MAIN_PERSONAL_ACCOUNT_LINK).click()
    time.sleep(1)
    inputs = driver.find_elements(*locators.LOGIN_FORM_INPUTS)
    inputs[0].send_keys(EMAIL)
    inputs[1].send_keys(PASSWORD)
    driver.find_element(*locators.LOGIN_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == BASE_URL
    driver.quit()

test_login_from_personal_account_button()

def test_login_from_registration_form():
    driver = webdriver.Chrome()
    driver.get(REGISTER_URL)
    driver.find_element(*locators.REGISTER_LOGIN_LINK).click()
    time.sleep(1)
    inputs = driver.find_elements(*locators.LOGIN_FORM_INPUTS)
    inputs[0].send_keys(EMAIL)
    inputs[1].send_keys(PASSWORD)
    driver.find_element(*locators.LOGIN_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == BASE_URL
    driver.quit()

test_login_from_registration_form()

def test_login_from_forgot_password_form():
    driver = webdriver.Chrome()
    driver.get(FORGOT_PASSWORD_URL)
    driver.find_element(*locators.FORGOT_PASSWORD_LOGIN_LINK).click()
    time.sleep(1)
    inputs = driver.find_elements(*locators.LOGIN_FORM_INPUTS)
    inputs[0].send_keys(EMAIL)
    inputs[1].send_keys(PASSWORD)
    driver.find_element(*locators.LOGIN_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == BASE_URL
    driver.quit()

test_login_from_forgot_password_form()