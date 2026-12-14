import logging
from pages.login_page import LoginPage

LOGGER = logging.getLogger(__name__)

def test_login_with_valid_credentials(driver):
    page = LoginPage(driver)
    page.open()
    page.login("tester", "password123")
    assert "Login successful!" in page.message()
    LOGGER.info("Valid login scenario passed")

def test_login_with_invalid_credentials(driver):
    page = LoginPage(driver)
    page.open()
    page.login("wrong-user", "wrong-password")
    assert "Invalid credentials" in page.message()

def test_login_rejects_empty_required_fields(driver):
    page = LoginPage(driver)
    page.open()
    page.submit_empty()
    assert driver.find_element("id", "login-username").get_attribute("required") is not None
    assert driver.find_element("id", "login-password").get_attribute("required") is not None
