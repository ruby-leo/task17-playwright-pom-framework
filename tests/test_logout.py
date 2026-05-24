from playwright.sync_api import expect

class TestLogoutFunction:
    def test_if_logout_is_working(self, page, login_page, dashboard_page, test_data, base_url):
        # 1. Perform Login
        login_page.perform_login(test_data["test_account_email"], test_data["test_account_password"])
        # 2. Logout
        dashboard_page.logout()
        # 3. Assert: Verify user is redirected out to the public landing page URL
        expect(page).to_have_url(f"{base_url}/courses/?current_tab=paidcourse")