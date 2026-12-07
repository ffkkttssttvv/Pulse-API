from pydantic_settings import BaseSettings, SettingsConfigDict

# Настройки. Читает переменные из .env файла
class Settings(BaseSettings):
    database_url: str
    secret_key: str
    access_token_expire_minutes: int = 60
    algorithm: str = "HS256"
    # env_file указывает, откуда брать переменные
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()