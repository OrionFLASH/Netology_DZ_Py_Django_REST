# Netology DRF — учебный проект Django REST Framework

Учебный Django-проект с реализацией заданий по курсу Нетологии (Django REST Framework). Каждое задание вынесено в отдельный подкаталог; общие настройки и маршрутизация находятся в корне проекта.

## Структура проекта

- **`config/`** — настройки Django-проекта: `settings.py`, корневой `urls.py`, `wsgi.py`, `asgi.py`.
- **`smart_home/`** — задание «Умный дом» (3.1 DRF intro):
  - приложение **`smart_home.measurement`**: модели датчиков и измерений температуры, REST API (CRUD по датчикам, создание измерений).
- **`Docs/`** — исходные формулировки заданий и дополнительные материалы (в т.ч. `README_smart_home_original.md`, `requests.http`).
- **`manage.py`** — точка входа для команд Django.

Маршрутизация:

- Админка: `/admin/`
- API задания «Умный дом»: префикс **`/api/`** (см. ниже).

## Установка и запуск

1. **Виртуальное окружение** (рекомендуется):

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   # или: venv\Scripts\activate  — Windows
   ```

2. **Зависимости:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Миграции:**

   ```bash
   python manage.py migrate
   ```

4. **Запуск сервера разработки:**

   ```bash
   python manage.py runserver
   ```

По умолчанию используется SQLite (`db.sqlite3` в корне). Для PostgreSQL скопируйте `.env.example` в `.env` и задайте переменные (см. комментарии в `.env.example`), в `config.settings` при `DJANGO_DB_ENGINE=postgresql` будет использована PostgreSQL.

## Задание «Умный дом» (каталог `smart_home/`)

Реализован REST API для датчиков температуры и их измерений.

### URL для проверки

- Список датчиков и создание датчика: **http://127.0.0.1:8000/api/sensors/**
- Конкретный датчик (просмотр/обновление): **http://127.0.0.1:8000/api/sensors/1/**
- Добавление измерения: **http://127.0.0.1:8000/api/measurements/**

### Сценарии тестирования

1. **Создать датчик**  
   `POST /api/sensors/` с телом: `{"name": "ESP32", "description": "Датчик на кухне"}`. Ожидается ответ 201 с полями `id`, `name`, `description`.

2. **Список датчиков**  
   `GET /api/sensors/`. Ожидается массив объектов с `id`, `name`, `description`.

3. **Изменить датчик**  
   `PATCH /api/sensors/1/` с телом, например: `{"description": "Перенес на балкон"}`. Ожидается обновлённый объект датчика.

4. **Добавить измерение**  
   `POST /api/measurements/` с телом: `{"sensor": 1, "temperature": 22.3}`. Ожидается 201 с созданным измерением.

5. **Информация по датчику**  
   `GET /api/sensors/1/`. Ожидается объект с `id`, `name`, `description` и массивом `measurements`. Каждое измерение содержит `temperature` (число), `created_at` (ISO 8601), при наличии — `image` (URL или null).

Примеры запросов в формате `.http` лежат в **`Docs/requests.http`** (удобно использовать в IDE с поддержкой HTTP-файлов).

### Формат ответов API

- Список датчиков: массив `[{ "id", "name", "description" }, ...]`.
- Детали датчика: `{ "id", "name", "description", "measurements": [ { "temperature", "created_at", "image" }, ... ] }`. Поле `temperature` в измерениях возвращается числом (в соответствии с примером из ТЗ).
- Создание датчика/измерения: объект с полями созданной сущности, код 201.

### Реализованный функционал

- **Модели:** Sensor (название, описание), Measurement (датчик, температура, дата/время `created_at` с `auto_now_add`, опционально изображение).
- **Сериализаторы:** SensorSerializer (краткий список), SensorDetailSerializer (с вложенным списком измерений), MeasurementSerializer (вывод измерения с числовым `temperature`), MeasurementCreateSerializer (создание измерения).
- **Эндпоинты:** GET/POST `/api/sensors/`, GET/PATCH/PUT `/api/sensors/<id>/`, POST `/api/measurements/`. Доп. задание: опциональное поле `image` у измерения.

Исходное ТЗ и подсказки сохранены в **`Docs/README_smart_home_original.md`**.

## История версий

- **0.1.1** — Обновление документации: формат ответов API, уточнение формата полей (temperature как число), раздел «Реализованный функционал».
- **0.1.0** — Инициализация проекта. Задание «Умный дом»: модели Sensor и Measurement, REST API (список/создание/обновление датчиков, создание измерений), опциональное поле изображения у измерения. Документация и исходные материалы в `Docs/`.
