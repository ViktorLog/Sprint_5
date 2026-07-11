import time

from selenium import webdriver

import locators


BASE_URL = "https://stellarburgers.education-services.ru/"
ACCOUNT_PROFILE_URL = "https://stellarburgers.education-services.ru/login"


def test_open_constructor_from_personal_account_by_constructor_link():
    driver = webdriver.Chrome()
    driver.get(ACCOUNT_PROFILE_URL)
    time.sleep(1)
    driver.find_element(*locators.MAIN_CONSTRUCTOR_LINK).click()
    time.sleep(1)
    assert driver.current_url == BASE_URL
    driver.quit()

test_open_constructor_from_personal_account_by_constructor_link()


def test_open_constructor_from_personal_account_by_logo():
    driver = webdriver.Chrome()
    driver.get(ACCOUNT_PROFILE_URL)
    time.sleep(1)
    driver.find_element(*locators.MAIN_LOGO_LINK).click()
    time.sleep(1)
    assert driver.current_url == BASE_URL
    driver.quit()

test_open_constructor_from_personal_account_by_logo()