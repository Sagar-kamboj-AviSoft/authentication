from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Auth System"
    SECRET_KEY: str

    class Config:
        env_file = ".env"
        case_sensitive = True,
        extra="allow"


settings = Settings()
