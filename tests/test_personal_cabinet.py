import time

from selenium import webdriver

import locators

BASE_URL = "https://stellarburgers.education-services.ru/"
LOGIN_URL = "https://stellarburgers.education-services.ru/login"

def test_open_personal_account():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.find_element(*locators.MAIN_PERSONAL_ACCOUNT_LINK).click()
    time.sleep(1)
    assert driver.current_url == LOGIN_URL
    driver.quit()

test_open_personal_account()