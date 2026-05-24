from playwright.sync_api import expect

class TestLoginFunction:
    def test_if_input_fields_are_present(self, login_page):
        # Playwright will automatically retry polling for up to 30 seconds here!
        # Timeout configuration can be modified in conftest.py file
        expect(login_page.email_box).to_be_visible()
        expect(login_page.password_box).to_be_visible()

    def test_if_sign_in_button_is_present(self, login_page):
        # login_page fixture is passed inside each of these functions as arguments, so that it auto navigates to login page
        # and makes all the login_page objects and functions available to the calling function
        expect(login_page.login_btn).to_be_visible()

    def test_login_with_valid_email_and_password(self, page, login_page, test_data, base_url):
        login_page.perform_login(test_data["test_account_email"], test_data["test_account_password"])
        # Explicitly waits for a specific URL navigation redirect to happen (up to the configured timeout)
        expect(page).to_have_url(f"{base_url}/courses/?current_tab=myCourses")

    def test_login_with_valid_email_but_invalid_password(self, login_page, test_data):
        login_page.perform_login(test_data["test_account_email"], "wrong_password")
        # Explicitly waits for the element to appear on screen (up to the configured timeout)
        expect(login_page.incorrect_email_or_pw_error_msg).to_be_visible()

    def test_login_without_any_credentials(self, login_page):
        login_page.click_login_btn()
        expect(login_page.no_credentials_error_msg).to_be_visible()

    def test_login_with_valid_email_but_empty_password(self, login_page, test_data):
        login_page.enter_email(test_data["test_account_email"])
        login_page.click_login_btn()
        expect(login_page.no_credentials_error_msg).to_be_visible()

    def test_login_with_invalid_email_format(self, login_page):
        login_page.perform_login("invalidEmailFormat", "AnyPassword123")
        expect(login_page.incorrect_email_or_pw_error_msg).to_be_visible()