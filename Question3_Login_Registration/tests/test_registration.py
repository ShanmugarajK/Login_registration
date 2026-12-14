from pages.registration_page import RegistrationPage

def test_registration_requires_mandatory_fields(driver):
    page = RegistrationPage(driver)
    page.open()
    page.submit_empty()
    assert "Please fill in all required fields." in page.message()

def test_registration_rejects_invalid_email(driver):
    page = RegistrationPage(driver)
    page.open()
    page.type_text(("id", "reg-firstname"), "Taylor")
    page.type_text(("id", "reg-lastname"), "Tester")
    page.type_text(("id", "reg-email"), "not-an-email")
    assert not page.email_is_valid()

def test_registration_with_valid_details(driver):
    page = RegistrationPage(driver)
    page.open()
    page.register("Taylor", "Tester", "taylor@example.com", "India")
    assert "Registration successful" in page.message()
