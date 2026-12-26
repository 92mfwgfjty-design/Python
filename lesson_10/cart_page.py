from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    """Класс для взаимодействия со страницей корзины."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу корзины и сохраняет драйвер."""
        self.driver = driver

        self.checkout_button = (
            By.ID,
            "checkout"
        )

    def checkout(self) -> None:
        """Нажимает кнопку перехода к оформлению заказа."""
        self.driver.find_element(
            *self.checkout_button
        ).click()
