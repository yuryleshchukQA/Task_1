## Задание 1: Юнит-тесты

### Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers

### Реализованные сценарии

Созданы юнит-тесты, покрывающие классы `Bun`, `Burger`, `Ingredient`, `Database`

Процент покрытия не ниже 70% (HTML-отчёт: `htmlcov/index.html` после `pytest --cov=...`).

### Структура проекта

- модули в корне: `bun.py`, `burger.py`, `ingredient.py`, `ingredient_types.py`, `database.py`
- `praktikum.py` — точка входа для ручного запуска сценария
- `tests` — юнит-тесты (`test_bun.py`, `test_burger.py` и т.д.); в `conftest.py` для pytest поднимается виртуальный пакет `praktikum` из этих файлов (исходники не меняются)
- `pytest.ini` — настройки pytest

### Запуск автотестов

**Установка зависимостей**

> `$ pip install -r requirements.txt`

**Запуск автотестов и создание HTML-отчета о покрытии**

> `$ pytest --cov=. --cov-config=.coveragerc --cov-report=html`

Покрытие считается по модулям с логикой заказа (`bun.py`, …, `database.py`), без каталога `tests` и без сценария `praktikum.py`.
