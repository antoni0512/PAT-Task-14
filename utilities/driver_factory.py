from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utilities.config_reader import config


class DriverFactory:
    """
    DriverFactory creates and returns WebDriver instance.
    """

    @staticmethod
    def get_driver():
        try:
            browser = config.get_value("browser")

            if browser.lower() == "chrome":
                chrome_options = webdriver.ChromeOptions()
                chrome_options.add_argument("--start-maximized")
                chrome_options.add_argument("--disable-notifications")

                driver = webdriver.Chrome(
                    service=Service(ChromeDriverManager().install()),
                    options=chrome_options
                )

                return driver

            raise Exception("Unsupported browser selected")

        except Exception as error:
            print(f"Browser launch failed: {error}")
            raise