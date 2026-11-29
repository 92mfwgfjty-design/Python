import json

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://gitflic.ru/"

ACCOUNT_1 = {
    "username": "sagak85",
    "profile_url": "https://gitflic.ru/user/sagak85",
    "cookies_file": "/tmp/gitflic_user1_cookies.json",
}

ACCOUNT_2 = {
    "username": "sagak85_2",
    "profile_url": "https://gitflic.ru/user/sagak85_2",
    "cookies_file": "/tmp/gitflic_user2_cookies.json",
}


def open_profile_with_cookies(driver, account):
    driver.get(BASE_URL)

    with open(account["cookies_file"], "r") as file:
        cookies = json.load(file)

    if not cookies:
        raise AssertionError("Файл cookies пустой")

    for cookie in cookies:
        driver.add_cookie(cookie)

    driver.refresh()
    driver.get(account["profile_url"])

    WebDriverWait(driver, 15).until(
        lambda d: (
            "@" + account["username"]
            in d.find_element(By.TAG_NAME, "body").text
        )
    )

    assert account["username"] in driver.title

    return driver.current_url


def test_switch_between_gitflic_accounts():
    driver = webdriver.Chrome()

    try:
        first_url = open_profile_with_cookies(
            driver, ACCOUNT_1
        )

        driver.delete_all_cookies()

        second_url = open_profile_with_cookies(
            driver, ACCOUNT_2
        )

        assert first_url != second_url

        assert first_url == ACCOUNT_1["profile_url"]
        assert second_url == ACCOUNT_2["profile_url"]

    finally:
        driver.quit()
