from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Page Object Model class for Zen Portal login page.
    """

    USERNAME_INPUT = (
        By.XPATH,
        "//input[@placeholder='Enter your mail' and @type='text']"
    )

    PASSWORD_INPUT = (
        By.XPATH,
        "//input[@placeholder='Enter your password ' and @type='password']"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and contains(@class,'primary-btn')]"
    )

    ERROR_MESSAGE = (
        By.XPATH,
        "//*[contains(text(),'Invalid') "
        "or contains(text(),'invalid') "
        "or contains(text(),'incorrect') "
        "or contains(text(),'required') "
        "or contains(text(),'Please')]"
    )

    def enter_username(self, username):
        """
        Enter email address.
        """
        self.enter_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        """
        Enter password.
        """
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_submit_button(self):
        """
        Click sign-in button.
        """
        self.click_element(self.SUBMIT_BUTTON)

    def login_to_zen_portal(self, username, password):
        """
        Login using username and password.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit_button()

    def is_username_input_box_available(self):
        """
        Validate username input box.
        """
        return (
            self.is_element_visible(self.USERNAME_INPUT)
            and self.is_element_enabled(self.USERNAME_INPUT)
        )

    def is_password_input_box_available(self):
        """
        Validate password input box.
        """
        return (
            self.is_element_visible(self.PASSWORD_INPUT)
            and self.is_element_enabled(self.PASSWORD_INPUT)
        )

    def is_submit_button_available(self):
        """
        Validate submit button.
        """
        return (
            self.is_element_visible(self.SUBMIT_BUTTON)
            and self.is_element_enabled(self.SUBMIT_BUTTON)
        )

    def get_login_error_message(self):
        """
        Get login error message.
        """
        return self.get_text(self.ERROR_MESSAGE)