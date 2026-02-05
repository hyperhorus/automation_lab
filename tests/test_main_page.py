import time

import pytest
from pages.main_page import PrincipalPage

@pytest.mark.skip
def test_main_page(driver):
    pagina_principal = PrincipalPage(driver)
    titulo_principal = pagina_principal.titulo_principal()
    assert "POPULAR PRODUCTS" in titulo_principal

@pytest.mark.skip
def test_sweater_colibri(driver):
    pagina_principal = PrincipalPage(driver)
    pagina_principal.sweater_colibri()
    mensaje = pagina_principal.sweater_name_displayed()
    assert "HUMMINGBIRD PRINTED SWEATER" in mensaje
    time.sleep(2)
    # mensaje = pagina_principal.sweater_colibri()
    #
