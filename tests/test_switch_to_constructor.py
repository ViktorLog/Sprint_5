from selenium import webdriver

from locators import Locators

from url import Url

class TestSwitch_to_constructort:

    def test_open_constructor_from_personal_account_by_constructor_link(self):
        driver = webdriver.Chrome()
        driver.get(Url.ACCOUNT_PROFILE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.MAIN_CONSTRUCTOR_LINK).click()
        assert driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).is_displayed()
        driver.quit()

    def test_open_constructor_from_personal_account_by_logo(self):
        driver = webdriver.Chrome()
        driver.get(Url.ACCOUNT_PROFILE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.MAIN_LOGO_LINK).click()
        assert driver.find_element(*Locators.MAIN_PERSONAL_ACCOUNT_LINK).is_displayed()
        driver.quit()
