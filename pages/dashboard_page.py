from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class DashboardPage(BasePage):
    """
    Page Object Model class for Zen Portal dashboard page.
    """

    PROFILE_MENU = (
        By.XPATH,
        "//div[contains(@class,'avatar-main-div')]"
    )

    LOGOUT_BUTTON = (
        By.XPATH,
        "//*[normalize-space()='Logout' "
        "or normalize-space()='Log out' "
        "or normalize-space()='Sign out' "
        "or contains(normalize-space(),'Logout')]"
    )

    def is_dashboard_displayed(self):
        """
        Validate successful login using URL change.
        """
        return self.wait_until_url_changes_from_login()

    def click_profile_menu(self):
        """
        Click profile/avatar dropdown.
        """
        profile_element = self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_MENU)
        )
        self.driver.execute_script("arguments[0].click();", profile_element)

    def click_logout_button(self):
        """
        Open profile dropdown and click logout.
        """
        try:
            self.click_profile_menu()

            logout_element = self.wait.until(
                EC.element_to_be_clickable(self.LOGOUT_BUTTON)
            )
            self.driver.execute_script("arguments[0].click();", logout_element)

        except TimeoutException:
            raise Exception("Logout button was not found after opening profile dropdown.")