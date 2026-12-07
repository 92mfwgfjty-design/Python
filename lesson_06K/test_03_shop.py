
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")

        wait = WebDriverWait(driver, 10)

        # Авторизация
        driver.find_element(
            By.ID, "user-name"
        ).send_keys("standard_user")

        driver.find_element(
            By.ID, "password"
        ).send_keys("secret_sauce")

        driver.find_element(
            By.ID, "login-button"
        ).click()

        # Добавляем три товара в корзину
        products = [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bolt-t-shirt",
            "add-to-cart-sauce-labs-onesie"
        ]

        for product in products:
            wait.until(
                EC.element_to_be_clickable(
                    (By.ID, product)
                )
            ).click()

        # Переходим в корзину
        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        # Нажимаем Checkout
        wait.until(
            EC.element_to_be_clickable(
                (By.ID, "checkout")
            )
        ).click()

        # Заполняем данные покупателя
        driver.find_element(
            By.ID, "first-name"
        ).send_keys("Test")

        driver.find_element(
            By.ID, "last-name"
        ).send_keys("User")

        driver.find_element(
            By.ID, "postal-code"
        ).send_keys("12345")

        # Нажимаем Continue
        driver.find_element(
            By.ID, "continue"
        ).click()

        # Получаем итоговую сумму
        total = wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        ).text

    finally:
        # Закрываем браузер
        driver.quit()

    # Проверяем итоговую сумму после закрытия браузера
    assert total == "Total: $58.29"
