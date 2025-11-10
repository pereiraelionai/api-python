from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.orm import declarative_base, DeclarativeMeta
from fastapi.templating import Jinja2Templates
from pathlib import Path
from typing import ClassVar


class Settings(BaseSettings):
    API_V1_STR: str = '/api/v1'
    BD_URL: str = "mysql+aiomysql://python-user:486211@178.128.5.236:3306/python"

    DB_BASE_MODEL: ClassVar[DeclarativeMeta] = declarative_base()

    TEMPLATES: ClassVar[Jinja2Templates] = Jinja2Templates(directory='templates')

    MEDIA: ClassVar[Path] = Path('media')

    JWT_SECRET: str = 'WGPDRqVs-ODLfzH-2U9kzLTZNTUH-bvJcl4jtBQhFuI'
    ALGORITHM: str = 'HS256'
    
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7

    model_config = SettingsConfigDict(case_sensitive=True)


settings = Settings()
