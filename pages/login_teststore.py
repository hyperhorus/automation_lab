from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    LOGIN_LINK = (By.XPATH, "//span[normalize-space()='Sign in']")
    EMAIL = (By.CSS_SELECTOR, "#field-email")
    PASSWORD = (By.CSS_SELECTOR, "#field-password")
    SIGNIN_BTN = (By.ID, "submit-login")
    TEXT_ERROR = (By.CSS_SELECTOR, ".alert.alert-danger")
    FORGOT_PASSWORD = (By.CSS_SELECTOR, "a[href='https://teststore.automationtesting.co.uk/index.php?controller=password']")
    EMAIL_FIELD_RESET = (By.CSS_SELECTOR, "#email")
    RESET_EMAIL_BTN = (By.CSS_SELECTOR, "#send-reset-link")

    def the_teststore_main_page(self):
        self.click(self.LOGIN_LINK)
        self.type_text(self.EMAIL, "hyperhorus@gmail.com")
        self.type_text(self.PASSWORD, "Pampi2021$")
        self.click(self.SIGNIN_BTN)

    def forgot_password(self):
        self.click(self.LOGIN_LINK)
        self.click(self.FORGOT_PASSWORD)
        self.type_text(self.EMAIL_FIELD_RESET, "hyperhorus@gmail.com")
        self.click(self.RESET_EMAIL_BTN)

    def get_error_message(self):
        return self.find(self.TEXT_ERROR).text
