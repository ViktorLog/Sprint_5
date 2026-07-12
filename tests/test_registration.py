from selenium import webdriver

import random as r

from locators import Locators

from url import Url

code = r.randint(100,999)

class TestRegistration:

    def test_successful_registration(self):
        driver = webdriver.Chrome()
        driver.get(Url.REGISTER_URL)
        driver.implicitly_wait(3)
        inputs = driver.find_elements(*Locators.REGISTER_FORM_INPUTS)
        inputs[0].send_keys("Иван")
        inputs[1].send_keys("test12"+str(code)+"6@ya.ru")
        inputs[2].send_keys("123456")
        driver.find_element(*Locators.REGISTER_BUTTON).click()
        assert driver.find_element(*Locators.LOGIN_BUTTON).is_displayed()
        driver.quit()

    def test_registration_with_incorrect_password(self):
        driver = webdriver.Chrome()
        driver.get(Url.REGISTER_URL)
        driver.implicitly_wait(3)
        inputs = driver.find_elements(*Locators.REGISTER_FORM_INPUTS)
        inputs[0].send_keys("Иван")
        inputs[1].send_keys("123@ya.ru")
        inputs[2].send_keys("123")
        driver.find_element(*Locators.REGISTER_BUTTON).click()
        assert driver.find_element(*Locators.REGISTER_PASSWORD_ERROR).is_displayed()
        driver.quit()
