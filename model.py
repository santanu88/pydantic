from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    age: int


user = User(name="Alice", email="alice@example.com", age=9)
print(user.age)  # "not a number" - no validation!


# Dataclasses vs Pydantic


from dataclasses import dataclass


@dataclass
class User:
    name: str
    email: str
    age: int


user = User(name="Alice", email="alice@example.com", age="not a number")
print(user.age)  # "not a number" - no validation!




#Validation in action


