import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


@allure.title("Проверка оформления заказа в интернет-магазине")
@allure.description(
    "Проверяет авторизацию пользователя, добавление трёх товаров "
    "в корзину и оформление заказа с проверкой итоговой суммы."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop():
    driver = webdriver.Chrome()

    try:
        with allure.step("Открываем интернет-магазин"):
            driver.get("https://www.saucedemo.com/")

        with allure.step("Авторизуемся под стандартным пользователем"):
            login_page = LoginPage(driver)
            login_page.login(
                "standard_user",
                "secret_sauce"
            )

        with allure.step("Ожидаем загрузки каталога товаров"):
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located(
                    (By.CLASS_NAME, "inventory_item")
                )
            )

        with allure.step("Добавляем три товара в корзину"):
            inventory_page = InventoryPage(driver)
            inventory_page.add_product("Sauce Labs Backpack")
            inventory_page.add_product("Sauce Labs Bolt T-Shirt")
            inventory_page.add_product("Sauce Labs Onesie")

        with allure.step("Открываем корзину"):
            inventory_page.open_cart()

        with allure.step("Переходим к оформлению заказа"):
            cart_page = CartPage(driver)
            cart_page.checkout()

        with allure.step("Заполняем данные покупателя"):
            checkout_page = CheckoutPage(driver)
            checkout_page.fill_customer_info(
                "Alejandro",
                "Manukyan",
                "353440"
            )

        with allure.step("Переходим к проверке заказа"):
            checkout_page.continue_checkout()

        with allure.step("Проверяем итоговую сумму заказа"):
            total = checkout_page.get_total()
            assert total == "Total: $58.29", (
                f"Ожидалась сумма $58.29, получена {total}"
            )

    finally:
        driver.quit()
