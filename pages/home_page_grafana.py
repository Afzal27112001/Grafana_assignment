from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)


class HomePage(BasePage):

    dashboard_menu = (By.XPATH, "//span[text()='Dashboards']")
    search_button = (By.XPATH, "//button[contains(.,'Search')]")
    search_input = (By.XPATH, "//input")
    dashboard_result = (By.XPATH, "//*[contains(text(),'Grafana Play Home')]")

    def open_dashboards(self):
        logger.info("Opening Dashboard menu")
        self.click(self.dashboard_menu)
        logger.info("Dashboard menu opened successfully")

    def search_dashboard(self, dashboard):
        logger.info(f"Searching for dashboard: {dashboard}")

        self.click(self.search_button)
        self.send_keys(self.search_input, dashboard)
        self.driver.find_element(*self.search_input).send_keys(Keys.ENTER)

        logger.info("Dashboard search completed")

    def open_dashboard(self):
        logger.info("Opening Grafana Play Home dashboard")
        self.click(self.dashboard_result)
        logger.info("Dashboard opened successfully")