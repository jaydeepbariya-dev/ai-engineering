from pydantic import BaseModel, Field


class User(BaseModel):
    id: int = Field(gt=1, description="the user first name", examples=["Alice", "John"])
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=18, lt=45)


user = User(id="2", name="Karan Patel", age="25")

print(user)
