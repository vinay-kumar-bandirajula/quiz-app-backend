from pydantic import BaseModel

class UserRegistrationModel(BaseModel):
    username: str = ""
    email: str = ""
    password: str = ""
    role: str = ""

class UserLoginModel(BaseModel):
    email_id: str = ""
    password: str = ""