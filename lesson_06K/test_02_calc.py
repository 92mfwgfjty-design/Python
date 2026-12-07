from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_calculator():
    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

        wait = WebDriverWait(driver, 60)

        # Устанавливаем задержку 45 секунд
        delay = wait.until(
            EC.visibility_of_element_located(
                (By.ID, "delay")
            )
        )

        delay.clear()
        delay.send_keys("45")

        # Нажимаем кнопки калькулятора
        driver.find_element(
            By.XPATH, "//span[text()='7']"
        ).click()

        driver.find_element(
            By.XPATH, "//span[text()='+']"
        ).click()

        driver.find_element(
            By.XPATH, "//span[text()='8']"
        ).click()

        driver.find_element(
            By.XPATH, "//span[text()='=']"
        ).click()

        # Ожидаем появления результата 15
        wait.until(
            lambda driver: driver.find_element(
                By.CLASS_NAME, "screen"
            ).text == "15"
        )

        # Проверяем результат
        result = driver.find_element(
            By.CLASS_NAME, "screen"
        ).text

        assert result == "15"

    finally:
        driver.quit()
