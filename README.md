# Python — автоматизация тестирования

Учебный проект по изучению Python и автоматизации тестирования.

## Урок 10 — Page Object и Allure

В папке `lesson_10` находятся автоматизированные тесты:
- Проверка работы калькулятора.
- Проверка оформления заказа в интернет-магазине SauceDemo.

В проекте используется паттерн Page Object и библиотека Allure для формирования тестовых отчётов.

## Установка

Установить Allure Pytest:

```bash
pip install allure-pytest
```

Установить Allure Commandline на macOS:

```bash
brew install allure
```

## Запуск тестов

```bash
pytest -v lesson_10 --alluredir=allure-results
```

## Просмотр Allure-отчёта

```bash
allure serve allure-results
```

Альтернативный вариант:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Папки `allure-results` и `allure-report` содержат служебные данные и не добавляются в Git.
