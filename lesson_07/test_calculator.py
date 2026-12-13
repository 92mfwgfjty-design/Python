from selenium import webdriver
from calculator_page import CalculatorPage


def test_calculator():
    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

        calculator = CalculatorPage(driver)

        calculator.set_delay(45)

        calculator.click_button("7")
        calculator.click_button("+")
        calculator.click_button("8")
        calculator.click_button("=")

        calculator.wait_for_calculation()

        result = calculator.get_result()

        assert result == "15", (
            f"Ожидался результат 15, получен {result}"
        )

    finally:
        driver.quit()
