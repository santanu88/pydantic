from openai import OpenAI
from pydantic import BaseModel
from dotenv import load_dotenv




load_dotenv()

class ProductInfo(BaseModel):
    name: str
    price: float
    category: str
    in_stock: bool

client = OpenAI()

response = client.responses.parse(
    model="gpt-4o",
    input="Extract: The new MacBook Pro costs $1999 and is available now in Electronics.",
    text_format=ProductInfo
)

product = response.output_parsed
print(product.name)      # MacBook Pro
print(product.price)     # 1999.0
print(product.category)  # Electronics
print(product.in_stock)  # True