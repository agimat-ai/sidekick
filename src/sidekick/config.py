"""Environment-backed runtime settings."""

from dataclasses import dataclass
from functools import lru_cache
import os
import warnings

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    pushover_token: str
    pushover_user: str
    pushover_url: str


def _require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        warnings.warn(f"Missing required environment variable: {name}", stacklevel=2)
        return ""
    print(f"{name} is present")
    return value


@lru_cache(maxsize=1)
def load_settings(load_dotenv_file: bool = True) -> Settings:
    if load_dotenv_file:
        load_dotenv(override=False)

    return Settings(
        openai_api_key=_require_env("OPENAI_API_KEY"),
        pushover_token=_require_env("PUSHOVER_TOKEN"),
        pushover_user=_require_env("PUSHOVER_USER"),
        pushover_url=_require_env("PUSHOVER_URL"),
    )
