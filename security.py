from passlib.context import CryptContext
from jose import jwt,JWTError
from datetime import datetime,timedelta


from config import ALGORITHM,SECRET_KEY,EXPIRES_IN,SQLALCHEMY_DATABASE_URI

context = CryptContext(schemes=['pbkdf2_sha256'], deprecated="auto")


def hashing_password(password:str)-> str:
    return context.hash(password)

def check_password(password:str,hashed:str)->bool:
    return context.verify(password,hashed)

def create_access_token(data:dict):
    to_encode = data.copy()
    expired_date = datetime.utcnow() + timedelta(minutes=EXPIRES_IN)
    to_encode.update({'exp':expired_date})
    
    try:
        token = jwt.encode(to_encode,SECRET_KEY,ALGORITHM)
        return token
    except JWTError as e:
        return f'Error: {e}'
