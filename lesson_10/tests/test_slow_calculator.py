"""Тест медленного калькулятора с разметкой Allure."""
import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.calculator_page import CalculatorPage

URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"


@pytest.fixture
def calculator_page(driver: WebDriver) -> CalculatorPage:
    """Открывает страницу калькулятора для каждого теста.

    :param driver: экземпляр веб-драйвера из фикстуры pytest
    :return: готовую к работе страницу калькулятора
    """
    page = CalculatorPage(driver)
    page.open(URL)
    return page


@allure.title("Сложение двух чисел на медленном калькуляторе")
@allure.description(
    "Тест проверяет, что калькулятор корректно вычисляет 7+8 "
    "при установленной задержке вычисления 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.BLOCKER)
def test_slow_calculator_addition(calculator_page: CalculatorPage) -> None:
    """Проверяет вычисление суммы 7+8 на медленном калькуляторе."""
    with allure.step("Устанавливаем задержку вычисления 45 секунд"):
        calculator_page.set_delay("45")

    with allure.step("Вводим выражение 7+8="):
        calculator_page.press_expression("7+8=")

    with allure.step("Проверяем, что на экране появился результат 15"):
        result: str = calculator_page.get_result("15")
        assert result == "15", f"Ожидали '15', на экране: '{result}'"
