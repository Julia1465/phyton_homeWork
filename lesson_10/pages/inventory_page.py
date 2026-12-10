"""PageObject страницы каталога товаров SauceDemo."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class InventoryPage:
    """Каталог товаров: добавление в корзину и переход в корзину."""

    ADD_TO_CART_ID: str = "add-to-cart-{slug}"
    CART_LINK: tuple[str, str] = (By.CSS_SELECTOR, ".shopping_cart_link")

    BACKPACK: str = "sauce-labs-backpack"
    BOLT_TSHIRT: str = "sauce-labs-bolt-t-shirt"
    ONESIE: str = "sauce-labs-onesie"

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу каталога.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver: WebDriver = driver

    def add_to_cart(self, slug: str) -> None:
        """Добавляет один товар в корзину по его идентификатору.

        :param slug: идентификатор товара, например 'sauce-labs-backpack'
        """
        self.driver.find_element(
            By.ID, self.ADD_TO_CART_ID.format(slug=slug)
        ).click()

    def add_products(self, slugs: list[str]) -> None:
        """Добавляет несколько товаров в корзину подряд.

        :param slugs: список идентификаторов товаров
        """
        for slug in slugs:
            self.add_to_cart(slug)

    def open_cart(self) -> None:
        """Открывает корзину по ссылке в шапке. Ничего не возвращает."""
        self.driver.find_element(*self.CART_LINK).click()
