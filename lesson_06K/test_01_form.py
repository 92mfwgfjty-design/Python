
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form():
    driver = webdriver.Safari()

    try:
        # Увеличиваем окно браузера
        driver.set_window_size(1200, 1000)

        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
        )

        wait = WebDriverWait(driver, 10)

        fields = {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "e-mail": "test@skypro.com",
            "phone": "+7985899998787",
            "city": "Москва",
            "country": "Россия",
            "job-position": "QA",
            "company": "SkyPro"
        }

        # Заполняем поля
        for field, value in fields.items():
            element = wait.until(
                EC.visibility_of_element_located(
                    (By.NAME, field)
                )
            )
            element.send_keys(value)

        # Находим кнопку Submit
        button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Submit']")
            )
        )

        # Нажимаем кнопку
        button.click()

        # Проверяем Zip code
        zip_code = wait.until(
            EC.visibility_of_element_located(
                (By.ID, "zip-code")
            )
        )

        assert "alert-danger" in zip_code.get_attribute("class")

        # Проверяем остальные поля
        for field in fields:
            element = wait.until(
                EC.visibility_of_element_located(
                    (By.ID, field)
                )
            )

            assert "alert-success" in element.get_attribute("class")

    finally:
        driver.quit()
