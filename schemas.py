import uuid

from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

CleanName = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=2, max_length=100),
]

class RegisterInput(BaseModel):
    name: CleanName
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)


class RegisterOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: uuid.UUID
    name: str
    email: EmailStr

class LoginInput(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)

class LoginOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: uuid.UUID
    name: str
    email: EmailStr
