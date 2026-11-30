from pydantic import BaseModel, field_validator


class User(BaseModel):
    username: str
    
    @field_validator("username")
    
    def validate_username(cls, v):  ##cls, 2 parameters to rembere for custom validation
        if " " in v:
            raise ValueError("Username cannot contain spaces")
        return v.lower()  # Normalize to lowercase

user = User(username="AlineSmith")

user = User(username="Aline Smith")
print(user.username)  # alicesmith


#Email validation
from pydantic import BaseModel, EmailStr


class User(BaseModel):
    email: EmailStr  # Built-in email validation



#URL validation

from pydantic import BaseModel, HttpUrl


class Link(BaseModel):
    url: HttpUrl  # Must be valid HTTP/HTTPS URL



#Constrained lists

from pydantic import BaseModel, Field


class Order(BaseModel):
    items: list[str] = Field(min_length=1)  # At least one item



#JSON Schema generation

from pydantic import BaseModel, Field


class User(BaseModel):
    name: str = Field(min_length=1, description="User's full name")
    age: int = Field(ge=0, description="User's age in years")

print(User.model_json_schema())