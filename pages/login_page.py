from playwright.sync_api import Page
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.email_box = page.get_by_label("Email Address")
        self.password_box = page.get_by_label("Password")
        self.login_btn = page.locator("#login-btn")
        self.incorrect_email_or_pw_error_msg = page.get_by_text("Incorrect Email or Password").first
        self.no_credentials_error_msg = page.get_by_text("Hey, Did you forgot your password? Try again.")

    def enter_email(self, email):
        self.email_box.fill(email)

    def enter_password(self, password):
        self.password_box.fill(password)

    def click_login_btn(self):
        self.login_btn.click()

    def perform_login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_btn()