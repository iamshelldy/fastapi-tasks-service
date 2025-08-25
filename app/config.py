import os
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables or .env file.
    Also, automatically generates .env file if it does not exist.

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

    class Config:
        env_file = Path(__file__).parents[1] / ".env"

    @classmethod
    def generate_env_file(cls):
        lines = []
        for field_name, field in cls.model_fields.items():
            default = field.default
            lines.append(f"{field_name}={default}")
        with open(cls.Config.env_file, "w") as f:
            f.write("\n".join(lines))

    def __init__(self, **kwargs):
        if not os.path.exists(self.Config.env_file):
            self.generate_env_file()
        super().__init__(**kwargs)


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
