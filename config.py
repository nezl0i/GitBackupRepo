import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    USER: str
    TOKEN: str
    BASE_URL: str
    PAGES: dict

    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    )

    def get_db_url(self):
        return f'{self.USER}:{self.TOKEN}@{self.BASE_URL}'


settings = Settings()
