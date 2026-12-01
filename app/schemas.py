
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import date as DateType
from typing import Literal, Optional


# User Registration
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8)


# User Response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


# User Login
class UserLogin(BaseModel):
    username: str
    password: str


# JWT Token Response
class Token(BaseModel):
    access_token: str
    token_type: str


# Transaction Create
class TransactionCreate(BaseModel):
    title: str = Field(min_length=1)
    amount: float = Field(gt=0)
    type: Literal["income", "expense"]
    category: str
    date: DateType = Field(default_factory=DateType.today)


# Transaction Update
class TransactionUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = Field(default=None, gt=0)
    type: Optional[Literal["income", "expense"]] = None
    category: Optional[str] = None
    date: Optional[DateType] = None


# Transaction Response
class TransactionResponse(BaseModel):
    id: int
    title: str
    amount: float
    type: str
    category: str
    date: DateType
    owner_id: int

    model_config = ConfigDict(from_attributes=True)

