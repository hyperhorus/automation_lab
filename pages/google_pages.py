from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class GoogleHomePage(BasePage):
    # Selectores (Locators)
    SEARCH_BOX = (By.NAME, 'q')
    SEARCH_BUTTON = (By.NAME, 'btnK')
    RESULT_AREA = (By.ID, 'search')

    def search_for(self, term):
        self.type_text(self.SEARCH_BOX, term)
        self.find(self.SEARCH_BOX).submit() #usamos el submit para evitar el menu flotante

