import pytest
from playwright.sync_api import Page

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.load_json_test_data import read_json

# This fixture navigates to Login Page and makes the Login Page Objects available to the calling function
@pytest.fixture(scope="function")
def login_page(page: Page, base_url: str) -> LoginPage:
    login_page = LoginPage(page)
    login_page.navigate(f"{base_url}/sign-in")
    return login_page

# This fixture returns the Dashboard Page Objects
@pytest.fixture(scope="function")
def dashboard_page(page: Page) -> DashboardPage:
    dashboard_page = DashboardPage(page)
    return dashboard_page

# This fixture returns all the test data from the test_data.json file
@pytest.fixture(scope="session")
def test_data():
    return read_json("test_data.json")