from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_TITLE: str = "Claims API"
    APP_DESCRIPTION: str = "Minimal API for insurance claims management"
    APP_VERSION: str = "1.0.0"
    
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    RELOAD: bool = True
    
    LOG_LEVEL: str = "info"


settings = Settings()