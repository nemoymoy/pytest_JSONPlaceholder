# Тестирование REST API JSONPlaceholder

Набор автоматизированных тестов для проверки базовых операций REST API на эндпоинте `/posts` публичного API JSONPlaceholder.

## Установка и настройка

1. Клонируйте репозиторий:
```bash
git clone <url-репозитория>
cd project
```

2. Создайте виртуальное окружение (опционально, но рекомендуется):
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Запуск тестов 

4. Для запуска всех тестов (с отображением имён тестов):
```bash
pytest tests/ -v
```

5. Для запуска конкретного теста:
```bash
pytest tests/test_posts_api.py::TestPosts::test_get_post -v
```

## Структура проекта

- `tests/` — директория с тестами:
  - `__init__.py` — инициализация пакета тестов;
  - `test_posts_api.py` — тесты для эндпоинта `/posts`;
  - `conftest.py` — фикстуры и настройки для тестов;
  - `add_foo.py` — дополнительные функции.
- `requirements.txt` — зависимости проекта;
- `README.md` — текущая документация;
- `.gitignore` — файлы, игнорируемые Git.

## Назначение файлов

- `conftest.py`: содержит фикстуры для настройки сессии запросов, базового URL и тестовых данных.
- `test_posts_api.py`: реализует тесты для операций CRUD на эндпоинте `/posts`.
- `add_foo.py`: содержит дополнительные функции (как пример принципа DRY).
- `requirements.txt`: перечисляет зависимости проекта с указанием версий.

## Ожидаемый вывод тестов

Пример успешного запуска:
```
============================= test session starts =============================
collecting ... collected 3 items

tests/test_posts_api.py::TestPosts::test_negative_cases[/posts/invalid] 
tests/test_posts_api.py::TestPosts::test_negative_cases[/posts/-1] 
tests/test_posts_api.py::TestPosts::test_negative_cases[/nonexistent] 

============================== 3 passed in 0.85s ==============================
PASSED [ 33%]PASSED [ 66%]PASSED [100%]
Process finished with exit code 0