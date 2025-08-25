import logging
import logging.config
import os
from enum import Enum
from pathlib import Path

from pydantic import SecretStr, ConfigDict
from pydantic_settings import BaseSettings

from app.tasks.enums import LoggingLevel


logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables or .env file.

    Attributes:
        DB_HOST (str): Database host, default "localhost".
        DB_PORT (int): Database port, default 5432.
        DB_NAME (str): Database name, default "db".
        DB_USER (str): Database username, default "user".
        DB_PASSWORD (SecretStr): Database password, default "password".

    Methods:
        generate_env_file(): Generates a .env file with default
                             settings if it doesn't exist.
    """

    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "db"
    DB_USER: str = "user"
    DB_PASSWORD: SecretStr = "password"
    PAGINATION_LIMIT: int = 100
    LOGGING_LEVEL: LoggingLevel = LoggingLevel.DEBUG

    model_config = ConfigDict(
        env_file=str(Path(__file__).parents[1] / ".env")
    )

    @classmethod
    def generate_env_file(cls):
        lines = []
        for field_name, field in cls.model_fields.items():
            if isinstance(field.default, Enum):
                lines.append(f"{field_name}={field.default.value}")
            else:
                lines.append(f"{field_name}={field.default}")
        with open(cls.model_config["env_file"], "w") as f:
            f.write("\n".join(lines))


SETTINGS = Settings()


def get_db_url() -> str:
    """
    Build the SQLAlchemy database URL from settings.

    Returns:
        str: Database URL in the format
             "postgresql+asyncpg://user:password@host:port/dbname"
    """

    return (
        f"postgresql+asyncpg://{SETTINGS.DB_USER}:"
        f"{SETTINGS.DB_PASSWORD.get_secret_value()}@"
        f"{SETTINGS.DB_HOST}:{SETTINGS.DB_PORT}/{SETTINGS.DB_NAME}"
    )


LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        'default': {
            '()': 'uvicorn.logging.DefaultFormatter',
            'fmt': '%(levelprefix)s %(message)s',
            'use_colors': None
        },
    },
    "handlers": {
        "default": {
            "class": "logging.StreamHandler",
            "formatter": "default",
        },
    },
    "root": {
        "level": SETTINGS.LOGGING_LEVEL.value,
        "handlers": ["default"],
    },
}


def setup_logging():
    logging.config.dictConfig(LOGGING_CONFIG)


def generate_config_file_if_does_not_exists() -> None:
    """
    Generates .env config file if it doesn't exist
    and the app is not running in Docker.
    """

    if os.environ.get("RUN_DOCKER", "false") == "true":
        return

    env_path = Settings.model_config["env_file"]

    if not os.path.exists(env_path):
        Settings.generate_env_file()
        logger.info(f".env file created at {env_path}")
    else:
        logger.info(f".env file already exists at {env_path}")
