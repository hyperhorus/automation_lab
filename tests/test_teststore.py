import time

import pytest
from pages.login_teststore import MainPage

@pytest.mark.skip
def test_successful_login(driver):
    main_page = MainPage(driver)
    main_page.the_teststore_main_page()

@pytest.mark.skip
def test_failed_login(driver):
    main_page = MainPage(driver)
    mensaje = main_page.get_error_message()
    assert "Authentication failed." in mensaje
    print(f"[INFO]: Mensaje: {mensaje}")

@pytest.mark.skip
def test_forget_password(driver):
    main_page = MainPage(driver)
    # main_page.the_teststore_main_page()
    main_page.forgot_password()
