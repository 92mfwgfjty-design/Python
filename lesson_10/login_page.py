from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    """Класс для взаимодействия со страницей авторизации."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу авторизации и сохраняет драйвер."""
        self.driver = driver

        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def login(self, username: str, password: str) -> None:
        """Вводит логин и пароль, затем нажимает кнопку входа."""
        self.driver.find_element(
            *self.username_input
        ).send_keys(username)

        self.driver.find_element(
            *self.password_input
        ).send_keys(password)

        self.driver.find_element(
            *self.login_button
        ).click()
