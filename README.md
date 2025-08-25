# FastAPI Tasks Service

## Описание
Приложение для получения и сохранения задач.

## Стек
* **Бэкенд**: FastAPI, Pydantic, SQLAlchemy
* **БД**: PostgreSQL
* **Контейнеризация**: Docker, Docker Compose
* **Тестирование**: PyTest, Swagger UI

## Навигация
* [Эндпоинты](#эндпоинты)
* [Схемы данных](#схемы-данных)
  * [Message](#message)
  * [TaskCreate](#taskcreate)
  * [TaskPartialUpdate](#taskpartialupdate)
  * [TaskRead](#taskread)
* [Предварительные требования](#предварительные-требования)
* [Деплой](#деплой)
  * [Локальная установка](#локальная-установка)
  * [Docker](#docker-деплой)
* [Тестирование](#тестирование)
  * [PyTest](#pytest)
  * [Swagger UI](#swagger-ui)

## Эндпоинты

| Метод | Путь | Описание | Запрос                                   | Ответ                       |
|-------|------|----------|------------------------------------------|-----------------------------|
| POST  | `/tasks` | Создать задачу | [TaskCreate](#taskcreate)                | [TaskRead](#taskread)       |
| GET   | `/tasks` | Получить список задач (с пагинацией) | Параметры: `page: int`, `limit: int`     | list[[TaskRead](#taskread)] |
| GET   | `/tasks/{task_id}` | Получить задачу по ID | `task_id: UUID`                          | [TaskRead](#taskread) / 404 |
| PUT   | `/tasks/{task_id}` | Полное обновление задачи | [TaskCreate](#taskcreate)                | [TaskRead](#taskread) / 404 |
| PATCH | `/tasks/{task_id}` | Частичное обновление задачи | [TaskPartialUpdate](#taskpartialupdate)  | [TaskRead](#taskread) / 404 |
| DELETE| `/tasks/{task_id}` | Удалить задачу | `task_id: UUID`                          | [Message](#message) / 404   |

## Схемы данных

### Message

Пример:
```json
{
  "message": "Task deleted",
  "detail": null
}
```

Поля:
* message — string | null, краткое сообщение о результате операции.
* detail — string | null, дополнительная информация или детальное описание ошибки.

### TaskCreate

Пример:
```json
{
  "title": "Задача",
  "description": "Подробное описание задачи",
  "status": "завершено"
}
```

Поля:
* title — string (1–100 символов), заголовок задачи.
* description — string (1–500 символов), подробное описание задачи.
* status — string, статус задачи, допустимые значения из перечисления `TaskStatus`:
  * "создано"
  * "в работе"
  * "завершено"

Примечание: если status не указан, по умолчанию используется "создано".

### TaskPartialUpdate

Пример:
```json
{
  "title": "Новое название задачи",
  "description": "Обновленное описание",
  "status": "в работе"
}
```

Поля:
* title — null | string (1–100 символов), заголовок задачи.
* description — null | string (1–500 символов), подробное описание задачи.
* status — null | string, статус задачи, допустимые значения из перечисления `TaskStatus`:
  * "создано"
  * "в работе"
  * "завершено"

Примечание: все поля опциональны, но должно быть передано как минимум одно поле.

### TaskRead

Пример:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "New task",
  "description": "Подробное описание задачи",
  "status": "в работе",
  "created_at": "2025-08-25T18:13:32.806392"
}
```

Поля:
* id — uuid, идентификатор задачи.
* title — string, заголовок задачи.
* description — string, подробное описание задачи.
* status — string, статус задачи.
* created_at — datetime, дата и время создания задачи.

## Предварительные требования:
[Git (для клонирования репозитория)](https://git-scm.com/downloads)
* Для запуска проекта на локальной машине:
  * [Python 3.11+](https://www.python.org/downloads/)
  * [PostgreSQL](https://www.postgresql.org/download/)
* Для запуска проекта в контейнере:
  * [Docker](https://docs.docker.com/get-docker/)

## Деплой
Клонируйте репозиторий:

```bash
git clone https://github.com/iamshelldy/tron-fastapi-service.git
cd tron-fastapi-service
```

Далее у тебя есть два варианта:
* [Локальная установка](#локальная-установка)
* [Docker](#docker-деплой)

### Локальная установка

Выполните из корня проекта следующие команды:\
Создайте виртуальное окружение:
```bash
python3 -m venv .venv  # На Windows: python -m venv .venv
source .venv/bin/activate  # На Windows: .venv\Scripts\activate
```
Установите зависимости Python:
```bash
pip install -r requirements.txt
```

Запустите проект:
```bash
uvicorn "app.main:app"
```

### Docker деплой

Соберите и запустите контейнер:
```bash
docker-compose up --build
```

## Тестирование

### PyTest
Запуск тестов, из корня проекта:
```bash
pytest tests/pytest
```
Проверка покрытия тестами:
```bash
pytest --cov=app tests/
```

### Swagger UI
Перейдите по адресу http://`host`:`port`/docs\
При настройках по умолчанию: http://localhost:8000/docs