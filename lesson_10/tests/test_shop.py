"""Сквозной тест покупки в магазине SauceDemo с разметкой Allure."""
import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
EXPECTED_TOTAL = "Total: $58.29"


@pytest.fixture
def shop(firefox_driver: WebDriver) -> dict:
    """Открывает магазин и собирает объекты всех страниц.

    :param firefox_driver: экземпляр веб-драйвера Firefox
    :return: словарь с объектами страниц логина, каталога, корзины и чекаута
    """
    login = LoginPage(firefox_driver)
    login.open(URL)
    WebDriverWait(firefox_driver, 10).until(
        EC.visibility_of_element_located(LoginPage.USERNAME)
    )
    return {
        "login": login,
        "inventory": InventoryPage(firefox_driver),
        "cart": CartPage(firefox_driver),
        "checkout": CheckoutPage(firefox_driver),
    }


@allure.step("Авторизуемся под пользователем {username}")
def login_as(login: LoginPage, username: str, password: str) -> None:
    """Выполняет авторизацию пользователя в магазине.

    :param login: страница логина
    :param username: имя пользователя
    :param password: пароль пользователя
    """
    login.login(username, password)


@allure.step("Добавляем товары в корзину")
def add_products_to_cart(inventory: InventoryPage) -> None:
    """Добавляет в корзину рюкзак, футболку и боди.

    :param inventory: страница каталога товаров
    """
    inventory.add_products([
        inventory.BACKPACK,
        inventory.BOLT_TSHIRT,
        inventory.ONESIE,
    ])


@allure.step("Открываем корзину и переходим к оформлению")
def go_to_checkout(inventory: InventoryPage, cart: CartPage) -> int:
    """Открывает корзину и переходит к оформлению заказа.

    :param inventory: страница каталога товаров
    :param cart: страница корзины
    :return: количество товаров в корзине
    """
    inventory.open_cart()
    items_count: int = cart.get_items_count()
    cart.click_checkout()
    return items_count


@allure.step("Заполняем форму покупателя и открываем итоги заказа")
def fill_checkout_form(checkout: CheckoutPage) -> str:
    """Заполняет данные покупателя и возвращает итоговую сумму.

    :param checkout: страница оформления заказа
    :return: итоговую сумму заказа в виде строки
    """
    checkout.fill_form("Иван", "Иванов", "630000")
    checkout.click_continue()
    total: str = checkout.get_total()
    return total


@allure.title("Полный сценарий покупки трёх товаров в магазине")
@allure.description(
    "Тест проходит весь путь покупателя: авторизация, добавление трёх "
    "товаров в корзину, оформление заказа и проверка итоговой суммы."
)
@allure.feature("Магазин SauceDemo")
@allure.severity(allure.severity_level.CRITICAL)
def test_full_purchase_flow(shop: dict, firefox_driver: WebDriver) -> None:
    """Проверяет сквозной сценарий покупки трёх товаров.

    :param shop: словарь с объектами страниц магазина
    :param firefox_driver: экземпляр веб-драйвера Firefox
    """
    login: LoginPage = shop["login"]
    inventory: InventoryPage = shop["inventory"]
    cart: CartPage = shop["cart"]
    checkout: CheckoutPage = shop["checkout"]

    login_as(login, USERNAME, PASSWORD)
    add_products_to_cart(inventory)
    items_count: int = go_to_checkout(inventory, cart)
    total: str = fill_checkout_form(checkout)

    with allure.step("Проверяем, что в корзине 3 товара"):
        assert items_count == 3, (
            f"В корзине {items_count} товаров, ожидали 3"
        )

    with allure.step("Проверяем итоговую сумму заказа"):
        assert total == EXPECTED_TOTAL, (
            f"Ожидали '{EXPECTED_TOTAL}', на странице: '{total}'"
        )
