from playwright.sync_api import Page
from pages.base_page import BasePage


class DashboardPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.profile_icon = page.get_by_alt_text("Profile", exact=True).first
        self.sign_out_link = page.get_by_text("Sign Out", exact=True).first

    def logout(self):
        self.profile_icon.click()
        self.sign_out_link.click()