from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    llm_api_key: SecretStr
    llm_model: str = "gpt-4o-mini"
    llm_base_url: str | None = None
    llm_timeout: float = Field(30, gt=0)
    max_upload_bytes: int = Field(5_000_000, gt=0)
    upload_dir: str = "data/uploads"
