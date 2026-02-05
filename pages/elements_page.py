from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ElementsPage(BasePage):
    # Dropdown Locators
    DROPDOWN = (By.ID, "dropdown")

    # Alert Locators
    JS_ALERT_BTN = (By.XPATH, "//button[text()='Click for JS Alert']")
    RESULT_MSG = (By.ID, "result")


    def select_option(self, option_text):
        self.select_by_text(self.DROPDOWN, option_text)

    def trigger_and_accept_alert(self):
        self.click(self.JS_ALERT_BTN)
        self.handle_alert("accept")