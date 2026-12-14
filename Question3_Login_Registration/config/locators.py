from selenium.webdriver.common.by import By

class LoginLocators:
    USERNAME = (By.ID, "login-username")
    PASSWORD = (By.ID, "login-password")
    SUBMIT = (By.ID, "login-submit")
    MESSAGE = (By.ID, "login-message")
    PASSWORD_TOGGLE = (By.ID, "login-password-toggle")

class RegistrationLocators:
    FIRST_NAME = (By.ID, "reg-firstname")
    LAST_NAME = (By.ID, "reg-lastname")
    EMAIL = (By.ID, "reg-email")
    COUNTRY = (By.ID, "reg-country")
    SUBMIT = (By.ID, "register-submit")
    CLEAR = (By.ID, "register-clear")
    MESSAGE = (By.ID, "register-message")
