"""Settings tipado via pydantic-settings."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    rpa_url: str = "https://www.saucedemo.com/"
    rpa_user: str = "standard_user"
    rpa_pass: str = "secret_sauce"
    headless: bool = False
    runs_dir: str = "runs"


settings = Settings()
