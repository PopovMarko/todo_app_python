from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="POSTGRES_")
    user: str
    password: str
    db: str
    host: str
    port: str


settings = Settings()
