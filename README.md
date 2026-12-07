REST API для управления задачами с современным веб-интерфейсом.

О проекте

Pulse — это пет-проект, созданный для демонстрации навыков backend-разработки. 
Помимо стандартного CRUD API, проект включает в себя полноценный адаптивный фронтенд с авторизацией и удобным управлением задачами.

**ОСОБЕННОСТИ:**

* Асинхронная работа с базой данных (SQLAlchemy 2.0 + Asyncpg)
* JWT-авторизация (Passlib + Python-Jose)
* Миграции базы данных (Alembic)
* Адаптивный веб-интерфейс (Tailwind CSS + Vanilla JS)
* Массовое удаление выполненных задач (Bulk delete)
* Тестирование (Pytest + HTTPX)
* Секретный вход администратора в Swagger UI

**СТЕК ТЕХНОЛОГИЙ:**

* Язык: Python 3.12
* Фреймворк: FastAPI
* База данных: PostgreSQL (в Docker)
* ORM: SQLAlchemy 2.0 (async)
* Валидация: Pydantic v2
* Миграции: Alembic
* Тестирование: Pytest, pytest-asyncio, httpx
* Менеджер пакетов: uv
* Контейнеризация: Docker, Docker Compose

ДЛЯ НАЧАЛА РАБОТЫ С ПРОЕКТОМ

**1)Убедитесь, что у вас установлены:**
* Python 3.12+
* uv
* Docker Desktop

2)Запуск

**1 шаг - Клонируйте репозиторий и установите зависимости:**

* git clone https://github.com/ffkkttssttvv/Pulse-API.git
* cd Pulse-API
* uv sync

**2 шаг - Создайте файл .env в корне проекта (на основе .env.example):**

* DATABASE_URL=postgresql+asyncpg://app:app@localhost:5432/taskmanager
* SECRET_KEY=secret-key
* ACCESS_TOKEN_EXPIRE_MINUTES=60

**3 шаг - Запустите базу данных и примените миграции:**

* docker compose up -d db
* uv run alembic upgrade head

**4 шаг - Запустите сервер:**

* uv run uvicorn app.main:app --reload

**ИСПОЛЬЗОВАНИЕ**

* Веб-интерфейс: http://127.0.0.1:8000
* Swagger UI (Документация API): http://127.0.0.1:8000/docs

АДМИНКА

Чтобы попасть в Swagger UI, на главной странице введите:
Логин: admin
Пароль: admin_72
