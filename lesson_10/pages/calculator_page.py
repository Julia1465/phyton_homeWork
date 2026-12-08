"""PageObject страницы slow-calculator с сайта bonigarcia.dev."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Страница «медленного калькулятора»: поле delay, экран и кнопки."""

    DELAY_INPUT: tuple[str, str] = (By.ID, "delay")
    SCREEN: tuple[str, str] = (By.CLASS_NAME, "screen")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу калькулятора.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 50)

    def open(self, url: str) -> None:
        """Открывает страницу по переданному адресу.

        :param url: адрес страницы калькулятора
        """
        self.driver.get(url)

    def set_delay(self, seconds: str) -> None:
        """Задаёт задержку вычисления в поле delay.

        :param seconds: значение задержки в секундах в виде строки
        """
        field = self.driver.find_element(*self.DELAY_INPUT)
        field.clear()
        field.send_keys(seconds)

    def press_button(self, value: str) -> None:
        """Нажимает одну кнопку калькулятора по её тексту.

        :param value: символ кнопки, например '7', '+' или '='
        """
        self.driver.find_element(
            By.XPATH, f"//span[text()='{value}']"
        ).click()

    def press_expression(self, expression: str) -> None:
        """Нажимает кнопки калькулятора посимвольно, как выражение.

        :param expression: строка выражения, например '7+8='
        """
        for char in expression:
            self.press_button(char)

    def get_result(self, expected: str) -> str:
        """Ждёт появления ожидаемого результата на экране и возвращает его.

        :param expected: ожидаемый текст результата
        :return: фактический текст с экрана калькулятора
        """
        self.wait.until(
            EC.text_to_be_present_in_element(self.SCREEN, expected)
        )
        return self.driver.find_element(*self.SCREEN).text
