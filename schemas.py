from pydantic import BaseModel
from datetime import date

class StudentSchema(BaseModel):
    id:int = None
    name:str 
    birth_day:date = None

class UserSchema(BaseModel):
    id:int = None
    fullname:str 
    email:str
    username:str
    password:str

class LoginSchema(BaseModel):
    username:str
    password:str
    
    