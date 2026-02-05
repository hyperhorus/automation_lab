import os
from datetime import datetime

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pathlib import Path

load_dotenv()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Tomar captura en base64 para embeberla directamente
            screenshot = driver.get_screenshot_as_base64()

            # HTML para mostrar la imagen en el reporte de Pytest
            html = f'<div><img src="data:image/png;base64,{screenshot}" alt="screenshot" ' \
                   f'style="width:300px;height:200px;" ' \
                   f'onclick="window.open(this.src)" align="right"/></div>'

            # Usamos el objeto "extra" de pytest-html para inyectar el contenido
            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                extra.append(pytest_html.extras.html(html))

    report.extra = extra


@pytest.fixture(scope="function")
def driver():
    # 1. Setup
    options = webdriver.ChromeOptions()
    # Para evitar bloqueos comunes en sitios corporativos
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.maximize_window()

    # 2. Navegación Inicial
    url = os.getenv("APP_URL")
    driver.get(url)

    yield driver  # Aquí se ejecutan los tests

    # 3. Teardown
    driver.quit()
