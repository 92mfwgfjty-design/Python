from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:

    def __init__(self, driver):
        self.driver = driver
        self.delay_input = (By.ID, "delay")
        self.result = (By.CSS_SELECTOR, ".screen")

    def set_delay(self, seconds):
        delay = self.driver.find_element(*self.delay_input)
        delay.clear()
        delay.send_keys(str(seconds))

    def click_button(self, button):
        locator = (
            By.XPATH,
            f"//span[text()='{button}']"
        )
        self.driver.find_element(*locator).click()

    def wait_for_calculation(self):
        WebDriverWait(self.driver, 50).until(
            lambda driver: driver.find_element(
                *self.result
            ).text == "15"
        )

    def get_result(self):
        return self.driver.find_element(*self.result).text
