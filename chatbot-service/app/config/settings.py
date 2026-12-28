from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o-mini"

    MONGODB_URI: str
    DATABASE_NAME: str = "enterprise_knowledge"
    COLLECTION_NAME: str = "document_chunks"
    VECTOR_INDEX_NAME: str = "vector_index"

    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384

    PORT: int = 8000

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
