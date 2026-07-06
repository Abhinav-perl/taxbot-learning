from pydantic import BaseModel


class Person(BaseModel):
    name: str
    company: str
    email: str
    phone_number: str