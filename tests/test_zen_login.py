import pytest

from utilities.driver_factory import DriverFactory
from utilities.config_reader import config
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


class TestZenPortalLogin:
    """
    Test class for Zen Portal login and logout functionality.
    """

    def setup_method(self):
        """
        Launch browser before each test.
        """
        self.driver = DriverFactory.get_driver()
        self.login_page = LoginPage(self.driver)
        self.dashboard_page = DashboardPage(self.driver)
        self.login_page.open_url(config.get_value("base_url"))

    def teardown_method(self):
        """
        Close browser after each test.
        """
        self.driver.quit()

    def test_successful_login(self):
        """
        Validate successful login using valid username and password.
        """
        self.login_page.login_to_zen_portal(
            config.get_value("valid_username"),
            config.get_value("valid_password")
        )

        assert self.dashboard_page.is_dashboard_displayed(), \
            f"Successful login failed. Current URL: {self.driver.current_url}"

    def test_unsuccessful_login(self):
        """
        Validate unsuccessful login using invalid username and password.
        """
        self.login_page.login_to_zen_portal(
            config.get_value("invalid_username"),
            config.get_value("invalid_password")
        )

        error_message = self.login_page.get_login_error_message()

        assert "/login" in self.driver.current_url or len(error_message.strip()) > 0, \
            "Unsuccessful login validation failed."

    def test_validate_username_password_input_boxes(self):
        """
        Validate username and password input boxes.
        """
        assert self.login_page.is_username_input_box_available(), \
            "Username input box is not displayed or enabled."

        assert self.login_page.is_password_input_box_available(), \
            "Password input box is not displayed or enabled."

    def test_validate_submit_button(self):
        """
        Validate submit button.
        """
        assert self.login_page.is_submit_button_available(), \
            "Submit button is not displayed or enabled."

    def test_logout_functionality(self):
        """
        Validate logout functionality after successful login.
        """
        self.login_page.login_to_zen_portal(
            config.get_value("valid_username"),
            config.get_value("valid_password")
        )

        assert self.dashboard_page.is_dashboard_displayed(), \
            "Login failed before logout validation."

        self.dashboard_page.click_logout_button()

        assert self.login_page.is_username_input_box_available(), \
            "Logout failed. Login page is not displayed."