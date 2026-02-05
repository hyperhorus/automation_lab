import pytest
from pages.windows_page import WindowsPage


def test_cambio_de_pestañas(driver):
    win_pg = WindowsPage(driver)
    driver.get("https://the-internet.herokuapp.com/windows")

    # 1. Guardamos la identidad de la ventana original
    main_window = driver.current_window_handle

    # 2. Abrimos la nueva ventana
    win_pg.open_new_window()

    # 3. Saltamos a la nueva ventana
    win_pg.switch_to_new_window()

    # 4. Validamos que estamos en la nueva (buscando el texto h3)
    texto_nueva_ventana = win_pg.find(WindowsPage.NEW_WINDOW_TEXT).text
    assert texto_nueva_ventana == "New Window"
    print("\n[PASSED]: Foco cambiado a la nueva pestaña exitosamente.")

    # 5. Cerramos y volvemos a la principal
    win_pg.close_current_and_switch_back(main_window)

    # 6. Validamos que estamos de vuelta
    assert "Opening a new window" in driver.page_source
    print("[PASSED]: Regreso a la ventana principal confirmado.")