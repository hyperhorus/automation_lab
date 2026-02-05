from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class PrincipalPage(BasePage):
    #Locators
    POPULAR_PRODUCTS = (By.CSS_SELECTOR, "section[class='featured-products clearfix'] h2[class='h2 products-section-title text-uppercase']")
    SWEATER_COLIBRI = (By.CSS_SELECTOR, "div[class='products row'] img[alt='Brown bear printed sweater']")
    DISPLAYED_SWEATER_NAME = (By.XPATH, "//h1[@class='h1']")


    def titulo_principal(self):
        return self.find(self.POPULAR_PRODUCTS).text

    def sweater_colibri(self):
        self.click(self.SWEATER_COLIBRI)
        #return self.find(self.DISPLAYED_SWEATER_NAME).text

    def sweater_name_displayed(self):
       return self.find(self.DISPLAYED_SWEATER_NAME).text


