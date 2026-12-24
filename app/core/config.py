from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
  app_name: str
  debug: bool
  
  database_url: str
  
  api_key: str
  
  log_level: Literal['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'] = 'INFO'
  
  model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')



@lru_cache
def get_settings() -> Settings:
  return Settings() # type: ignore


settings = get_settings()