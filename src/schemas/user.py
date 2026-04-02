from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    is_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class AIQueryCreate(BaseModel):
    query: str

class AIQueryResponse(BaseModel):
    id: int
    query: str
    response: str | None
    created_at: datetime
    
    class Config:
        from_attributes = True