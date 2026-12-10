# ДЗ №10 — Allure

Автотесты на Selenium + pytest с разметкой Allure.

## Описание проекта

Проект проверяет два сценария:

- медленный калькулятор (сложение 7+8 при задержке 45 секунд);
- сквозную покупку в магазине SauceDemo: авторизация, добавление трёх товаров в корзину, оформление заказа, проверка итоговой суммы.

Тесты размечены шагами (`allure.step`) и декораторами `@allure.title`, `@allure.description`, `@allure.feature`, `@allure.severity`.

## Установка

Зависимости устанавливаются командой:

```bash
pip install -r requirements.txt
```

Дополнительно должен быть установлен Allure Commandline (проверка: `allure --version`).

## Запуск тестов для формирования отчёта

Выполните из корня папки `lesson_10`:

```bash
pytest --alluredir=allure-results
```

Результаты сохраняются в папку `allure-results`.

## Просмотр сформированного отчёта

Быстрый просмотр (временный отчёт, открывается в браузере):

```bash
allure serve allure-results
```

Сгенерировать отчёт на диск и открыть его:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

После команды `allure open` отчёт откроется в браузере по адресу `http://localhost:57369`. Сгенерированный отчёт остаётся на диске и доступен без запущенного терминала — достаточно открыть файл `allure-report/index.html`.

## Примечание

Папки `allure-results` и `allure-report` не добавляются в git (см. `.gitignore`), пушить можно только пустые версии.
