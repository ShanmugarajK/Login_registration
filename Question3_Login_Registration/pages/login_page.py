from pages.base_page import BasePage
from config.locators import LoginLocators as L
from config.settings import BASE_URL

class LoginPage(BasePage):
    def open(self):
        self.driver.get(BASE_URL)

    def login(self, username, password):
        self.type_text(L.USERNAME, username)
        self.type_text(L.PASSWORD, password)
        self.click(L.SUBMIT)

    def submit_empty(self):
        self.click(L.SUBMIT)

    def message(self):
        return self.text_of(L.MESSAGE)

    def toggle_password(self):
        self.click(L.PASSWORD_TOGGLE)

    def password_input_type(self):
        return self.driver.find_element(*L.PASSWORD).get_attribute("type")
