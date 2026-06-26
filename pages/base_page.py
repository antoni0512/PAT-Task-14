from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utilities.config_reader import config


class BasePage:
    """
    BasePage contains reusable Selenium actions using explicit wait.
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, int(config.get_value("timeout")))

    def open_url(self, url):
        """
        Open application URL.
        """
        try:
            self.driver.get(url)
        except Exception as error:
            print(f"Unable to open URL: {error}")
            raise

    def wait_for_visibility(self, locator):
        """
        Wait until element is visible.
        """
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            print(f"Element not visible: {locator}")
            raise

    def wait_for_clickable(self, locator):
        """
        Wait until element is clickable.
        """
        try:
            return self.wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            print(f"Element not clickable: {locator}")
            raise

    def enter_text(self, locator, text):
        """
        Enter text in input box.
        """
        element = self.wait_for_visibility(locator)
        element.clear()
        element.send_keys(text)

    def click_element(self, locator):
        """
        Click an element.
        """
        element = self.wait_for_clickable(locator)
        element.click()

    def get_text(self, locator):
        """
        Get text from element.
        """
        try:
            return self.wait_for_visibility(locator).text
        except TimeoutException:
            return ""

    def is_element_visible(self, locator):
        """
        Check whether element is visible.
        """
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
        except NoSuchElementException:
            return False

    def is_element_enabled(self, locator):
        """
        Check whether element is enabled.
        """
        try:
            return self.wait_for_visibility(locator).is_enabled()
        except TimeoutException:
            return False
        except NoSuchElementException:
            return False

    def wait_until_url_changes_from_login(self):
        """
        Wait until URL moves away from login page.
        """
        try:
            self.wait.until(lambda driver: "/login" not in driver.current_url)
            return True
        except TimeoutException:
            return False