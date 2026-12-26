from selenium.webdriver.common.by import By


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver
        self.cart_link = (
            By.CLASS_NAME,
            "shopping_cart_link"
        )

    def add_product(self, product_name):
        product = self.driver.find_element(
            By.XPATH,
            f"//div[@class='inventory_item' "
            f"and .//div[text()='{product_name}']]"
        )

        add_button = product.find_element(
            By.TAG_NAME,
            "button"
        )

        add_button.click()

    def open_cart(self):
        self.driver.find_element(
            *self.cart_link
        ).click()
