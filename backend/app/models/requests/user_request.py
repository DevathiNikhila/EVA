import datetime

from pydantic import BaseModel, Field


class UserRequest(BaseModel):
    name: str
    email: str
    password: str
    lastLogin: datetime.datetime
    createdAt: datetime.datetime
    phone: str = Field(..., min_length=10, max_length=10, regex=r"^[0-9]+$")