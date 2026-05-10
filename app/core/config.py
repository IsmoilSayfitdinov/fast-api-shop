from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Fast Api Shop"
    debug: bool = True
    
    DATABASE_URL: str
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
    ]
    
    static_dir: str = 'static'
    image_dir: str = "static/images"
    
    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()