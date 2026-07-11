import time
from selenium import webdriver

import locators

BASE_URL = "https://stellarburgers.education-services.ru/"

def test_switch_to_buns_section():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.find_element(*locators.CONSTRUCTOR_SAUCES_TAB).click()
    time.sleep(1)
    driver.find_element(*locators.CONSTRUCTOR_BUNS_TAB).click()
    time.sleep(1)
    assert driver.find_element(*locators.CONSTRUCTOR_BUNS_TITLE).is_displayed()
    driver.quit()

test_switch_to_buns_section()

def test_switch_to_sauces_section():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.find_element(*locators.CONSTRUCTOR_SAUCES_TAB).click()
    time.sleep(1)
    assert driver.find_element(*locators.CONSTRUCTOR_SAUCES_TITLE).is_displayed()
    driver.quit()

test_switch_to_sauces_section()

def test_switch_to_fillings_section():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.find_element(*locators.CONSTRUCTOR_FILLINGS_TAB).click()
    time.sleep(1)
    assert driver.find_element(*locators.CONSTRUCTOR_FILLINGS_TITLE).is_displayed()
    driver.quit()

test_switch_to_fillings_section()
