import time
from selenium import webdriver

import random as r

import locators

REGISTER_URL = "https://stellarburgers.education-services.ru/register"
LOGIN_URL = "https://stellarburgers.education-services.ru/login"

code = r.randint(100,999)

def test_successful_registration():
    driver = webdriver.Chrome()
    driver.get(REGISTER_URL)
    inputs = driver.find_elements(*locators.REGISTER_FORM_INPUTS)
    inputs[0].send_keys("Иван")
    inputs[1].send_keys("test12"+str(code)+"6@ya.ru")
    inputs[2].send_keys("123456")
    driver.find_element(*locators.REGISTER_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == LOGIN_URL
    driver.quit()

test_successful_registration()

def test_registration_with_incorrect_password():
    driver = webdriver.Chrome()
    driver.get(REGISTER_URL)
    inputs = driver.find_elements(*locators.REGISTER_FORM_INPUTS)
    inputs[0].send_keys("Иван")
    inputs[1].send_keys("123@ya.ru")
    inputs[2].send_keys("123")
    driver.find_element(*locators.REGISTER_BUTTON).click()
    time.sleep(1)
    assert driver.find_element(*locators.REGISTER_PASSWORD_ERROR).is_displayed()
    driver.quit()

test_registration_with_incorrect_password()