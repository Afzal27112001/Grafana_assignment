import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config.environment import Environment


class BaseTest:

    @pytest.fixture(autouse=True)
    def setup(self):
        """
        Launch browser before every test and quit after execution.
        """

        chrome_options = Options()

        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--disable-popup-blocking")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )

        # Explicit wait
        self.driver.implicitly_wait(5)

        # Open Application
        self.driver.get(Environment.BASE_URL)

        yield

        self.driver.quit()
