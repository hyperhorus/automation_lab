import pytest
from pages.google_pages import GoogleHomePage

@pytest.mark.skip
def test_google_search_pom(driver):
    # Instanciamos la pagina pasandole el driver de la fixture
    google = GoogleHomePage(driver)

    # Ejecutamos la accion de negocio
    google.search_for("Coches rosas")

    # Verificamos
    assert google.find(GoogleHomePage.RESULT_AREA).is_displayed()