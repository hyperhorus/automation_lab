from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class WindowsPage(BasePage):
    CLICK_HERE_LINK = (By.LINK_TEXT, "Click Here")
    NEW_WINDOW_TEXT = (By.TAG_NAME, "h3")

    def open_new_window(self):
        self.click(self.CLICK_HERE_LINK)