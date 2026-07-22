from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)


class DashboardPage(BasePage):

    title = (By.CSS_SELECTOR, "h1")

    def get_dashboard_title(self):
        logger.info("Reading dashboard title")
        return self.get_text(self.title)