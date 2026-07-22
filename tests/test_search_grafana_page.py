from pages.home_page_grafana import HomePage
from pages.dashboard_page import DashboardPage


class TestDashboardSearch:

    def test_search_dashboard(self, driver):

        driver.get("https://play.grafana.org")

        home = HomePage(driver)
        dashboard = DashboardPage(driver)

        home.open_dashboards()

        home.search_dashboard("Grafana Play Home")

        home.open_dashboard()

        # Assertion
        assert dashboard.get_dashboard_title() == "Welcome to Grafana Play"