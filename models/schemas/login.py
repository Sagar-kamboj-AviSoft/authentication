# schemas.py

from pydantic import BaseModel, EmailStr

class SignupRequest(BaseModel):
    email: EmailStr
    mobile_number: str
    name:str
    password: str

class Response(BaseModel):
    status:bool
    message:str
    data:dict
    status_code:int
    
class SignupResponse(Response):
    pass

class LoginResponse(Response):
    pass
    
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str