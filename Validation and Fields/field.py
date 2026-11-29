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


#Numeric constraints
from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str
    price: float = Field(gt=0)           # Greater than 0
    quantity: int = Field(ge=0)          # Greater than or equal to 0
    discount: float = Field(ge=0, le=10)  # Between 0 and 10

product = Product(
    name="Widget",
    price=29.99,
    quantity=100,
    discount=0.15
)



#Default values with Field

from pydantic import BaseModel, Field


##seta an default value Field(default="2000")
class APIConfig(BaseModel):
    api_key: str
    model: str = Field(default="gpt-4")
    max_tokens: int = Field(default=1000, ge=1, le=4096)
    temperature: float = Field(default=0.7, ge=0, le=2)

# Only api_key required
config = APIConfig(api_key="sk-abc123")

print(config.model)        # gpt-4
print(config.max_tokens)   # 1000
print(config.temperature)  # 0.7



#Field descriptions 

from pydantic import BaseModel, Field


class Order(BaseModel):
    order_id: str = Field(description="Unique order identifier")
    total: float = Field(gt=0, description="Order total in USD")
    items: int = Field(ge=1, description="Number of items in order")


    #useful api description or for llm model to understand better