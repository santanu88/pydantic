from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    age: int


def main():
    user = User(name="Alice", email="alice@example.com", age=30)
    print(f"User: {user.name}")
    print(f"Email: {user.email}")
    print(f"Age: {user.age}")


if __name__ == "__main__":
    main()




########## Type Hints



name: str = "Dave"
age: int = 30
price: float = 19.99
is_active: bool = True


#in function parameter

def create_user(name, email, age):
    # What types are these supposed to be?
    pass

def create_user2(name: str, email: str, age: int) -> dict: #here  -> dict: this means that the output is type hints
    # Crystal clear
    pass



#Container types
#For collections of data, you specify what's inside:

# List of strings
tags: list[str] = ["python", "pydantic", "fastapi"]

# List of integers
quantities: list[int] = [1, 5, 3, 2]

# Dictionary with string keys and integer values
word_counts: dict[str, int] = {"error": 12, "warning": 5}

# Dictionary with string keys and string values
settings: dict[str, str] = {"theme": "dark", "language": "en"}



#optional

from typing import Optional

# These mean the same thing
middle_name: Optional[str] = None

# or in this |
middle_name: str | None = None




#Common type hint patterns 

from typing import Optional, Literal

# Required string
name: str

# Optional string (can be None)
nickname: str | None = None

# String with default
country: str = "USA"

# List of items
items: list[str] = []

# Dictionary
metadata: dict[str, str] = {}

# Specific allowed values
role: Literal["admin", "user", "guest"] = "user"