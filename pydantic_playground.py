from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="Mariia", age="hello")

print(user)