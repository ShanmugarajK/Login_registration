from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from config.locators import RegistrationLocators as R
from config.settings import BASE_URL

class RegistrationPage(BasePage):
    def open(self):
        self.driver.get(BASE_URL)

    def register(self, first_name, last_name, email, country):
        self.type_text(R.FIRST_NAME, first_name)
        self.type_text(R.LAST_NAME, last_name)
        self.type_text(R.EMAIL, email)
        Select(self.wait.until(lambda d: d.find_element(*R.COUNTRY))).select_by_visible_text(country)
        self.click(R.SUBMIT)

    def submit_empty(self):
        self.click(R.SUBMIT)

    def message(self):
        return self.text_of(R.MESSAGE)

    def email_is_valid(self):
        field = self.driver.find_element(*R.EMAIL)
        return self.driver.execute_script("return arguments[0].checkValidity()", field)

    def clear(self):
        self.click(R.CLEAR)
