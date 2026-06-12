"""Configuration — all settings in ONE place, read from the environment.

Never hardcode things like database URLs, secret keys, or feature flags in
your code. Put them here. pydantic-settings can also load them from a .env
file automatically. For now we keep it as a simple class.
"""


class Settings:
    APP_NAME: str = "FastAPI Learn"
    VERSION: str = "0.1.0"
    DEBUG: bool = True


settings = Settings()
