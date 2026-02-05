import pytest
from pages.elements_page import ElementsPage

@pytest.mark.skip
def test_dropdown_and_alerts(driver):
    elements_pg = ElementsPage(driver)

    # 1. Probar Dropdown
    # driver.get("https://the-internet.herokuapp.com/dropdown")
    # elements_pg.select_option("Option 2")
    # Verificación rápida
    #assert "Option 2" in driver.page_source

    # 2. Probar Alerta
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    elements_pg.trigger_and_accept_alert()
    assert "You successfully clicked an alert" in elements_pg.find(ElementsPage.RESULT_MSG).text