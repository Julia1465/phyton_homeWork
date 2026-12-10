"""PageObject страницы оформления заказа SauceDemo."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    """Оформление заказа: форма покупателя, итоги и кнопка завершения."""

    FIRST_NAME: tuple[str, str] = (By.ID, "first-name")
    LAST_NAME: tuple[str, str] = (By.ID, "last-name")
    POSTAL_CODE: tuple[str, str] = (By.ID, "postal-code")
    CONTINUE_BUTTON: tuple[str, str] = (By.ID, "continue")
    FINISH_BUTTON: tuple[str, str] = (By.ID, "finish")
    TOTAL_LABEL: tuple[str, str] = (By.CSS_SELECTOR, ".summary_total_label")
    SUBTOTAL_LABEL: tuple[str, str] = (
        By.CSS_SELECTOR, ".summary_subtotal_label"
    )

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу оформления заказа.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 10)

    def enter_first_name(self, value: str) -> None:
        """Вводит имя покупателя в соответствующее поле.

        :param value: имя покупателя
        """
        self.driver.find_element(*self.FIRST_NAME).send_keys(value)

    def enter_last_name(self, value: str) -> None:
        """Вводит фамилию покупателя в соответствующее поле.

        :param value: фамилия покупателя
        """
        self.driver.find_element(*self.LAST_NAME).send_keys(value)

    def enter_postal_code(self, value: str) -> None:
        """Вводит почтовый индекс в соответствующее поле.

        :param value: почтовый индекс
        """
        self.driver.find_element(*self.POSTAL_CODE).send_keys(value)

    def fill_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Заполняет всю форму данных покупателя.

        :param first_name: имя покупателя
        :param last_name: фамилия покупателя
        :param postal_code: почтовый индекс
        """
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    def click_continue(self) -> None:
        """Нажимает кнопку Continue для перехода к итогам заказа."""
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def click_finish(self) -> None:
        """Нажимает кнопку Finish для завершения заказа."""
        self.driver.find_element(*self.FINISH_BUTTON).click()

    def get_total(self) -> str:
        """Ждёт появления итоговой суммы и возвращает её текст.

        :return: строка вида 'Total: $58.29'
        """
        self.wait.until(
            lambda d: self.driver.find_element(*self.TOTAL_LABEL).text
        )
        return self.driver.find_element(*self.TOTAL_LABEL).text

    def get_subtotal(self) -> str:
        """Возвращает текст промежуточной суммы товаров.

        :return: строка вида 'Item total: $57.99'
        """
        return self.driver.find_element(*self.SUBTOTAL_LABEL).text
