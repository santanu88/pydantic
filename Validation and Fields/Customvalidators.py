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