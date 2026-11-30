from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    
    api_key: str
    database_url: str
    debug: bool = False
   

settings = Settings()#This is where Pydantic Settings reads the .env file, loads the values, validates them, and creates a settings object.
print(settings.api_key)  # sk-abc123