DATABASE_URL = "sqlite:///backend/app/db/bearings.db"

class Settings(BaseSettings):
    openai_api_key: str
    openai_api_base: str = "https://api.openai.com/v1"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "bearings"
    db_url: str = "sqlite:///./bearings.db"
    embed_model: str = "text-embedding-3-small"

    class Config:
        env_file = ".env"

settings = Settings()
