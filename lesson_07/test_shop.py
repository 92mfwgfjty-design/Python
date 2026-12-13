from selenium import webdriver

from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


def test_shop():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")

        login_page = LoginPage(driver)
        login_page.login(
            "standard_user",
            "secret_sauce"
        )

        inventory_page = InventoryPage(driver)
        inventory_page.add_product("Sauce Labs Backpack")
        inventory_page.add_product("Sauce Labs Bolt T-Shirt")
        inventory_page.add_product("Sauce Labs Onesie")
        inventory_page.open_cart()

        cart_page = CartPage(driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_customer_info(
            "Alejandro",
            "Manukyan",
            "353440"
        )

        checkout_page.continue_checkout()

        total = checkout_page.get_total()

        assert total == "Total: $58.29", (
            f"Ожидалась сумма $58.29, получена {total}"
        )

    finally:
        driver.quit()
