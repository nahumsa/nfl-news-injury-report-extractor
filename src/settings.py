from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    news_data_api_key: str
    gemini_api_key: str
    gemini_model: str = "gemini-2.5-flash-lite"
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str

    class Config:
        env_file = ".env"

    def get_postgres_uri(self):
        return f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}@{self.postgres_host}:5432/{self.postgres_db}"

settings = Settings()
