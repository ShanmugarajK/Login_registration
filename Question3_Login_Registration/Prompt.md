# GenAI Prompt – Question 3: Login and Registration Automation

## Role
Act as a senior Python Selenium automation engineer and test-framework designer.

## Application
URL: https://qapracticehub.com/#forms

## Objective
Design and implement automated tests for the Login and Registration sections using Python, Selenium WebDriver, pytest, and the Page Object Model.

## Requirements
1. Inspect the target page and confirm the actual field identifiers, button identifiers, validation messages, and supported country options before finalizing locators.
2. Centralize all locators in `config/locators.py`.
3. Keep browser settings and the base URL in `config/settings.py`.
4. Implement shared browser interactions and explicit waits in `pages/base_page.py`.
5. Implement separate `LoginPage` and `RegistrationPage` page objects.
6. Cover valid login, invalid login, required-field validation, mandatory registration fields, invalid email validation, and valid registration.
7. Use pytest fixtures for browser setup and teardown. Always close the browser reliably.
8. Add useful logging and clear assertions.
9. Keep tests independent and avoid depending on test execution order.
10. Include requirements, pytest configuration, README, and execution instructions.
11. Do not claim tests passed unless they have actually been run against the target application.

## Deliverables
- Complete runnable test code and supporting files.
- Page objects for Login and Registration.
- Centralized locators and configuration.
- `Prompt.md` containing this prompt.
- README with setup and run commands.

## Important
The page's live DOM may change. Verify locators against the current page rather than guessing. If an element or message differs, document the observed behavior and update the test accordingly. Use explicit waits instead of fixed sleeps.
