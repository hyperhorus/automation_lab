import time

import pytest
from pages.iframe_page import IFramePage

@pytest.mark.skip
def test_interaccion_con_iframe(driver):
    iframe_pg = IFramePage(driver)

    #driver.get("https://the-internet.herokuapp.com/iframe")
    iframe_pg.escribir_en_editor("bueno")
    titulo1 = iframe_pg.buscar_titulo()
    # test_text = "Hola Guillermo, esto es Automation Pro."
    # iframe_pg.escribir_en_editor(test_text)
    assert "This is a sample page" in titulo1 # self.driver.find_element(*self.EDITOR_BODY).text
    iframe_pg.salir_del_frame()


@pytest.mark.skip
def test_interaccion_con_iframe2(driver):
    iframe_pg = IFramePage(driver)
    iframe_pg.segundo_frame()
    titulo2 = iframe_pg.buscar_titulo()
    assert "This is a sample page" in titulo2  # self.driver.find_element(*self.EDITOR_BODY).text
    # print(f"h1 {iframe_pg}")
    # Validamos que después de salir, podemos interactuar con la página principal
    # Buscamos el título H3 que está FUERA del iframe
    # titulo = iframe_pg.find((iframe_pg.TAG_NAME)).text
    # assert "An iFrame containing" in titulo
    # print(f"\n[PASSED]: Texto escrito y regreso exitoso al contenido principal.")