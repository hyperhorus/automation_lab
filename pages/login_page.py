from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button.radius")
    MESSAGE_BANNER = (By.ID, "flash")

    def login(self, user, pwd):
        self.type_text(self.USERNAME_FIELD, user)
        self.type_text(self.PASSWORD_FIELD, pwd)
        self.click(self.LOGIN_BUTTON)

    def get_message(self):
        """Retorna el texto del banner de éxito o error."""
        return self.find(self.MESSAGE_BANNER).text