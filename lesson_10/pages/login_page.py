"""PageObject страницы авторизации магазина SauceDemo."""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Страница логина: поля учётных данных и сообщение об ошибке."""

    USERNAME: tuple[str, str] = (By.ID, "user-name")
    PASSWORD: tuple[str, str] = (By.ID, "password")
    LOGIN_BUTTON: tuple[str, str] = (By.ID, "login-button")
    ERROR_MESSAGE: tuple[str, str] = (
        By.CSS_SELECTOR, "h3[data-test='error']"
    )

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу логина.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 10)

    def open(self, url: str) -> None:
        """Открывает страницу по переданному адресу.

        :param url: адрес страницы логина
        """
        self.driver.get(url)

    def enter_username(self, username: str) -> None:
        """Вводит имя пользователя в поле логина.

        :param username: имя пользователя
        """
        self.driver.find_element(*self.USERNAME).send_keys(username)

    def enter_password(self, password: str) -> None:
        """Вводит пароль в поле пароля.

        :param password: пароль пользователя
        """
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def click_login(self) -> None:
        """Нажимает кнопку входа. Ничего не возвращает."""
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login(self, username: str, password: str) -> None:
        """Выполняет полный сценарий авторизации.

        :param username: имя пользователя
        :param password: пароль пользователя
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_text(self) -> str:
        """Ждёт появления сообщения об ошибке и возвращает его текст.

        :return: текст сообщения об ошибке авторизации
        """
        self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return self.driver.find_element(*self.ERROR_MESSAGE).text
