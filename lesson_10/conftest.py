"""Общие фикстуры pytest: браузеры Chrome и Firefox для тестов."""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import (
    Options as FirefoxOptions,
)


@pytest.fixture
def driver() -> webdriver.Chrome:
    """Создаёт Chrome с развёрнутым на весь экран окном.

    :return: экземпляр веб-драйвера Chrome
    """
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    try:
        yield driver
    finally:
        try:
            driver.quit()
        except Exception:
            pass


@pytest.fixture
def firefox_driver() -> webdriver.Firefox:
    """Создаёт Firefox с окном 1920x1080.

    :return: экземпляр веб-драйвера Firefox
    """
    options = FirefoxOptions()
    driver = webdriver.Firefox(options=options)
    driver.set_window_size(1920, 1080)
    try:
        yield driver
    finally:
        try:
            driver.quit()
        except Exception:
            pass
