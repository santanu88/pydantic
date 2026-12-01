from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    
    api_key: str
    database_url: str
    debug: bool = False
   

settings = Settings()#This is where Pydantic Settings reads the .env file, loads the values, validates them, and creates a settings object.
print(settings.api_key)  # sk-abc123



#Handling secrets
from pydantic import SecretStr
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    api_key: SecretStr
    database_password: SecretStr

settings = Settings()

# Secrets are hidden when printed
print(settings.api_key)  # **********

# Access the actual value when needed
actual_key = settings.api_key.get_secret_value()






from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    api_key: SecretStr
    database_url: str
    database_password: SecretStr
    debug: bool = False


settings = Settings()

##another file

from config import settings

# Secret values are masked when printed
print(settings.api_key)
# **********

print(settings.database_password)
# **********

print(settings.debug)
# True