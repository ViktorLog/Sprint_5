from selenium import webdriver

from locators import Locators

from url import Url

class TestPersonal_cabinet:

    def test_open_personal_account(self):
        driver = webdriver.Chrome()
        driver.get(Url.BASE_URL)
        driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).click()
        assert driver.find_element(*Locators.LOGIN_BUTTON).is_displayed()
        driver.quit()
