from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates

from app.api.v1.router import api_router

description = """
* 📝 **Создание и редактирование задач**
* 🔍 **Фильтрация по статусу и приоритету**
* 🔐 **JWT-авторизация**
"""

tags_metadata = [
    {"name": "auth", "description": "Операции для входа и получения токена."},
    {"name": "users", "description": "Регистрация новых пользователей."},
    {"name": "tasks", "description": "Управление задачами (CRUD)."},
    {"name": "health", "description": "Проверка работоспособности сервиса."},
]

app = FastAPI(
    title="Pulse - Task Manager API",
    description=description,
    version="1.0.0",
    contact={
        "name": "ffkttssttvv",
        "url": "https://github.com/ffkttssttvv",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    openapi_tags=tags_metadata,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="app/templates")

app.include_router(api_router)

@app.get("/", include_in_schema=False)
async def read_index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/health", tags=["health"], summary="Проверка статуса сервера")
async def health() -> dict[str, str]:
    return {"status": "ok"}