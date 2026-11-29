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


from pydantic import BaseModel


class User(BaseModel):
    name: str
    age: int

# String "25" becomes integer 25
user = User(name="Alice", age="25") # It converts compatible types automatically:
print(user.age)        # 25
print(type(user.age))  # <class 'int'>




#Required vs optional fields
# flexibility
from pydantic import BaseModel


class User(BaseModel):
    name: str              # Required
    email: str             # Required
    age: int | None = None # Optional (has default)

# Works - age is optional
user = User(name="Alice", email="alice@example.com")
print(user.age)  # None

# Also works - providing age
user = User(name="Bob", email="bob@example.com", age=25)
print(user.age)  # 25





#Default values


from pydantic import BaseModel


class APIConfig(BaseModel):
    api_key: str
    model: str = "gpt-4"
    max_tokens: int = 1000
    temperature: float = 0.7

# Only api_key is required
config = APIConfig(api_key="sk-abc123")

print(config.model)       # gpt-4
print(config.max_tokens)  # 1000


#Converting to JSON

from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    age: int

user = User(name="Alice", email="alice@example.com", age=30)

# Convert to JSON string

json_string = user.model_dump_json()
print(json_string)
# {"name":"Alice","email":"alice@example.com","age":30}


#Creating from a dictionary

#so if wer get any response from an extaernal api and then wewany check it from our validation

from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    age: int

# Data from an API response
data = {"name": "Alice", "email": "alice@example.com", "age": 30}

# Option 1: Unpack the dict (simple, common)
user = User(**data)

# Option 2: Use model_validate (explicit, more options)
user = User.model_validate(data)




#Models as type hints


from pydantic import BaseModel


#type
class User(BaseModel):
    name: str
    email: str

def greet_user(user: User) -> str: #used here
    return f"Hello, {user.name}!"

def load_user(data: dict) -> User: # the function is expected to return a User object.
    return User.model_validate(data) #checks the data with our pydantic valkidation

# IDE knows 'user' is a User, autocomplete works
user = load_user({"name": "Alice", "email": "alice@example.com"})


message = greet_user(user)

print(message)  # Hello, Alice!




#example

from pydantic import BaseModel


class WeatherResponse(BaseModel):
    city: str
    temperature: float
    humidity: int
    description: str

# Simulating API response
api_data = {
    "city": "Amsterdam",
    "temperature": 18.5,
    "humidity": 75,
    "description": "Partly cloudy"
}

# Validate and parse
weather = WeatherResponse.model_validate(api_data)

print(f"Weather in {weather.city}: {weather.temperature}°C")
print(f"Humidity: {weather.humidity}%")
print(f"Conditions: {weather.description}")




#Strict mode
#By default, Pydantic coerces compatible types (like "25" to 25). If you want to disable this and require exact types, use strict mode:

from pydantic import BaseModel, ConfigDict


class StrictUser(BaseModel):
    model_config = ConfigDict(strict=True)
    
    name: str
    age: int

# This will fail - no coercion allowed
user1 = StrictUser(name="Alice", age="25")
user2 = StrictUser(name="Alice", age=25)
# ValidationError: Input should be a valid integer