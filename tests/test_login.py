import  pytest
from pages.login_page import LoginPage
import json

def load_test_data(file_path):
    with open(file_path) as f:
        return json.load(f)

# Definimos los datos: (usuario, password, mensaje_esperado)
data_login = [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("usuario_invalido", "SuperSecretPassword!", "Your username is invalid!"),
    ("tomsmith", "password_erroneo", "Your password is invalid!"),
    ("", "", "Your username is invalid!")
]

@pytest.mark.skip
@pytest.mark.parametrize("data", load_test_data("data/users.json"))
def test_login_json(driver, data):
    login_pg = LoginPage(driver)
    login_pg.login(data["user"], data["pwd"])
    assert data["msg"] in login_pg.get_message()

@pytest.mark.skip
@pytest.mark.parametrize("user, pwd, expected_msg", data_login)
def test_login_variaciones(driver, user, pwd, expected_msg):
    """Pruebas multiples combinaciones de login con un solo bloque de código"""
    login_pg = LoginPage(driver)

    login_pg.login(user, pwd)
    mensaje = login_pg.get_message()
    assert expected_msg in mensaje
    print(f"\n[INFO]: Validado usuario '{user}' - Resultado esperado: '{expected_msg}'")

@pytest.mark.skip
def test_login_exitoso(driver):
    login_pg = LoginPage(driver)

    # Credenciales correctas del sitio de pruebas
    login_pg.login("tomsmith", "SuperSecretPassword!")

    mensaje = login_pg.get_message()
    assert "You logged into a secure area!" in mensaje
    print("\n[PASSED]: El usuario pudo ingresar correctamente.")

@pytest.mark.skip
def test_login_fallido_usuario_invalido(driver):
    login_pg = LoginPage(driver)

    # Intento con usuario inexistente
    login_pg.login("guillermo_qa", "password123")

    mensaje = login_pg.get_message()
    assert "your username is invalid!" in mensaje
    print("\n[PASSED]: El sistema rechazó correctamente al usuario inválido.")