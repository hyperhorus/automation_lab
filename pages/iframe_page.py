from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class IFramePage(BasePage):
    # El ID del iframe mismo
    #IFRAME_ID = (By.ID, "mce_0_ifr")
    IFRAME_ID = (By.ID, "frame1")
    IFRAME2_ID = (By.ID, "frame2")
    # El cuerpo del editor de texto (dentro del iframe)
    EDITOR_BODY = (By.ID, "tinymce")
    TAG_NAME = (By.ID, "sampleHeading")


    def escribir_en_editor(self, texto):
        # 1. Entrar al iframe
        self.switch_to_iframe(self.IFRAME_ID)
        #self.switch_to_default_content()

        # 2. Interactuar
    def buscar_titulo(self):
        return self.find(self.TAG_NAME).text
        print(f"ldsgdlgjdlfjgdlfkjg {elh1.text}")
        # campo = self.find(self.EDITOR_BODY)
        # print(f"campo {campo.text}")
        # campo.clear()
        # campo.send_keys(texto)

        # 3. SALIR (Regla de oro de Senior: nunca dejes el driver dentro)
        self.switch_to_default_content()

    def segundo_frame(self):
        self.switch_to_iframe(self.IFRAME2_ID)
    def salir_del_frame(self):
        self.switch_to_default_content()