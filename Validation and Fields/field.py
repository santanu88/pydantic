from pydantic import BaseModel, Field

 
class User(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0, le=120)
    email: str

user = User(name="Alice", age=30, email="alice@example.com")
user = User(name="Alice", age=122, email="alice@example.com")

"""
gt - Greater than
ge - Greater than or equal to
lt - Less than
le - Less than or equal to
"""