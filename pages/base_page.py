from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click(self, locator):
        logger.info(f"Clicking on element: {locator}")
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def send_keys(self, locator, value):
        logger.info(f"Entering '{value}' into {locator}")
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(value)

    def get_text(self, locator):
        logger.info(f"Getting text from: {locator}")
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    def is_visible(self, locator):
        logger.info(f"Checking visibility of: {locator}")
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).is_displayed()

    def wait_for_visibility(self, locator):
        logger.info(f"Waiting for visibility of: {locator}")
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_title(self):
        logger.info("Getting browser title")
        return self.driver.title