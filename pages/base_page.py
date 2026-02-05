import time

from selenium.common import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoAlertPresentException, TimeoutException


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        """Espera y retorna un elemento."""
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            print(f"\n[ERROR]: El elemento {locator} no apareció tras 10 segundos.")
            raise  # Re-lanzamos el error para que el test se marque como fallido
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """Espera a que sea clickable y hace click."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        """Limpia y escribe en un campo."""
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    # Agregar a tu clase BasePage
    def select_by_text(self, locator, text):
        """Selecciona una opción de un dropdown por su texto visible."""
        el = self.find(locator)
        dropdown = Select(el)
        dropdown.select_by_visible_text(text)

    def handle_alert(self, action="accept", timeout=5):
        """
        Versión robusta para manejar alertas con esperas explícitas.
        """
        try:
            # Esperamos explícitamente a que la alerta aparezca
            WebDriverWait(self.driver, timeout).until(EC.alert_is_present())

            alert = self.driver.switch_to.alert
            alert_text = alert.text

            if action == "accept":
                alert.accept()
            elif action == "dismiss":
                alert.dismiss()

            print(f"[INFO]: Alerta detectada y gestionada: {alert_text}")
            return alert_text

        except (NoAlertPresentException, TimeoutException):
            print("[ERROR]: La alerta no apareció en el tiempo esperado.")
            raise  # Lanzamos el error para que el test falle con una causa clara

            # Agregar a BasePage

    def switch_to_iframe(self, locator):
        """Espera a que el iframe esté disponible y cambia el foco a él."""
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))

    def switch_to_default_content(self):
        """Regresa el foco a la página principal (fuera del iframe)."""
        self.driver.switch_to.default_content()

    # Agregar a BasePage

    def get_window_handles(self):
        """Retorna la lista de todas las pestañas abiertas."""
        return self.driver.window_handles

    def switch_to_new_window(self):
        """Cambia el foco a la ventana más reciente que se abrió."""
        self.wait.until(lambda d: len(d.window_handles) > 1)
        original_window = self.driver.current_window_handle
        all_windows = self.get_window_handles()

        for window in all_windows:
            if window != original_window:
                self.driver.switch_to.window(window)
                break

    def close_current_and_switch_back(self, original_window_handle):
        """Cierra la pestaña actual y regresa a la principal."""
        self.driver.close()
        self.driver.switch_to.window(original_window_handle)