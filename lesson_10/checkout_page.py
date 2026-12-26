from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CheckoutPage:
    """Класс для взаимодействия со страницей оформления заказа."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу оформления заказа."""
        self.driver = driver

        self.first_name_input = (
            By.ID,
            "first-name"
        )

        self.last_name_input = (
            By.ID,
            "last-name"
        )

        self.postal_code_input = (
            By.ID,
            "postal-code"
        )

        self.continue_button = (
            By.ID,
            "continue"
        )

        self.total_label = (
            By.CLASS_NAME,
            "summary_total_label"
        )

    def fill_customer_info(
        self,
        first_name: str,
        last_name: str,
        postal_code: str
    ) -> None:
        """Заполняет имя, фамилию и почтовый индекс покупателя."""
        self.driver.find_element(
            *self.first_name_input
        ).send_keys(first_name)

        self.driver.find_element(
            *self.last_name_input
        ).send_keys(last_name)

        self.driver.find_element(
            *self.postal_code_input
        ).send_keys(postal_code)

    def continue_checkout(self) -> None:
        """Нажимает кнопку продолжения оформления заказа."""
        self.driver.find_element(
            *self.continue_button
        ).click()

    def get_total(self) -> str:
        """Возвращает текст с итоговой суммой заказа."""
        return self.driver.find_element(
            *self.total_label
        ).text
