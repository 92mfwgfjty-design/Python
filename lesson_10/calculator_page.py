from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """Класс для взаимодействия со страницей калькулятора."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу калькулятора и сохраняет драйвер."""
        self.driver = driver
        self.delay_input = (By.ID, "delay")
        self.result = (By.CSS_SELECTOR, ".screen")

    def set_delay(self, seconds: int) -> None:
        """Устанавливает задержку вычисления в секундах."""
        delay = self.driver.find_element(*self.delay_input)
        delay.clear()
        delay.send_keys(str(seconds))

    def click_button(self, button: str) -> None:
        """Находит и нажимает указанную кнопку калькулятора."""
        locator = (
            By.XPATH,
            f"//span[text()='{button}']"
        )
        self.driver.find_element(*locator).click()

    def wait_for_calculation(self) -> None:
        """Ожидает появления результата вычисления 15."""
        WebDriverWait(self.driver, 50).until(
            lambda driver: driver.find_element(
                *self.result
            ).text == "15"
        )

    def get_result(self) -> str:
        """Возвращает текст результата вычисления."""
        return self.driver.find_element(*self.result).text
