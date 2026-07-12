from selenium import webdriver

from locators import Locators

from url import Url

class TestConstructor:

    def test_switch_to_buns_section(self):
        driver = webdriver.Chrome()
        driver.get(Url.BASE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.CONSTRUCTOR_SAUCES_TAB).click()
        driver.find_element(*Locators.CONSTRUCTOR_BUNS_TAB).click()
        assert driver.find_element(*Locators.CONSTRUCTOR_BUNS_TITLE).is_displayed()
        driver.quit()

    def test_switch_to_sauces_section(self):
        driver = webdriver.Chrome()
        driver.get(Url.BASE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.CONSTRUCTOR_SAUCES_TAB).click()
        assert driver.find_element(*Locators.CONSTRUCTOR_SAUCES_TITLE).is_displayed()
        driver.quit()

    def test_switch_to_fillings_section(self):
        driver = webdriver.Chrome()
        driver.get(Url.BASE_URL)
        driver.implicitly_wait(3)
        driver.find_element(*Locators.CONSTRUCTOR_FILLINGS_TAB).click()
        assert driver.find_element(*Locators.CONSTRUCTOR_FILLINGS_TITLE).is_displayed()
        driver.quit()
