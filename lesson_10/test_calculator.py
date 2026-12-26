import allure
from selenium import webdriver
from calculator_page import CalculatorPage


@allure.title("Проверка сложения двух чисел в калькуляторе")
@allure.description(
    "Проверяет сложение чисел 7 и 8 "
    "с задержкой вычисления 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_calculator():
    driver = webdriver.Chrome()

    try:
        with allure.step("Открываем страницу калькулятора"):
            driver.get(
                "https://bonigarcia.dev/selenium-webdriver-java/"
                "slow-calculator.html"
            )

        calculator = CalculatorPage(driver)

        with allure.step("Устанавливаем задержку 45 секунд"):
            calculator.set_delay(45)

        with allure.step("Вводим выражение 7 + 8"):
            calculator.click_button("7")
            calculator.click_button("+")
            calculator.click_button("8")
            calculator.click_button("=")

        with allure.step("Ожидаем завершения вычисления"):
            calculator.wait_for_calculation()

        with allure.step("Проверяем результат вычисления"):
            result = calculator.get_result()

            assert result == "15", (
                f"Ожидался результат 15, получен {result}"
            )

    finally:
        driver.quit()
