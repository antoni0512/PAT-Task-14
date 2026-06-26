import configparser
import os


class ConfigReader:
    """
    Reads values from config.properties file.
    """

    def __init__(self):
        self.config = configparser.ConfigParser()

        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(base_dir, "config.properties")

        with open(config_path, "r") as file:
            config_data = "[DEFAULT]\n" + file.read()

        self.config.read_string(config_data)

    def get_value(self, key):
        """
        Return value for given key from config.properties.
        """
        return self.config["DEFAULT"].get(key)


config = ConfigReader()