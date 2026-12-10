"""PageObject страницы корзины SauceDemo."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    """Корзина: список товаров и кнопка перехода к оформлению."""

    CHECKOUT_BUTTON: tuple[str, str] = (By.ID, "checkout")
    CART_ITEMS: tuple[str, str] = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAMES: tuple[str, str] = (
        By.CSS_SELECTOR, ".cart_item .inventory_item_name"
    )

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу корзины.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver: WebDriver = driver

    def click_checkout(self) -> None:
        """Нажимает кнопку перехода к оформлению заказа."""
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

    def get_items_count(self) -> int:
        """Возвращает количество товаров в корзине.

        :return: число товаров в корзине
        """
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_items_names(self) -> list[str]:
        """Возвращает названия всех товаров в корзине.

        :return: список строк с названиями товаров
        """
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [element.text for element in elements]
