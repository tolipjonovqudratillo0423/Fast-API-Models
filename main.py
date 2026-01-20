from fastapi import FastAPI, Path,Depends
from sqlalchemy.orm import Session
from typing import Annotated,Union
from fastapi.security import OAuth2PasswordBearer
from jose import jwt,JWTError
from fastapi import HTTPException, status

from database import SessionCreator,get_db
from schemas import UserSchema,LoginSchema
from config import ALGORITHM,SECRET_KEY
from security import hashing_password,check_password,create_access_token
import models

app = FastAPI(title='My First API')

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login/")

@app.get(path="/users/")
async def User_all(db:Session = Depends(get_db)):
    users = db.query(models.User).all()
    return {'data':users}
    

@app.get(path='/user/{user_id}')
async def Second_view(
                      user_id: Annotated[int, Path(ge=0)],
                      course: Union[str, None] = None,
                      year: Union[int, None] = None,
                      db:Session = Depends(get_db),
                      ):
    
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    return {"data":{
        'user': user,
        "course": course,
        'year': year
    }}
  

@app.post(path='/user/register/')
async def Create_user(user:UserSchema,db:Session = Depends(get_db)):
    
    user_db = db.query(models.User)
    
    user_db = models.User()
    user_db.fullname = user.fullname
    user_db.email = user.email
    user_db.username = user.username
    
    password = hashing_password(user.password)
    user_db.password = password
    
    
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    
    return 'Succesfully Created'

@app.put(path='/user/update/{user_id}')
async def update_user(user_id: int, 
                      user: UserSchema,
                      db: Session = Depends(get_db)):
    user_db = db.query(models.User).filter(models.User.id == user_id).first()
    
    if user_db is None:
        return "Student not found"
    
    user_db.fullname = user.fullname
    user_db.username = user.username
    user_db.password = user.password
    user_db.email = user.email
    
    db.commit()
    db.refresh(user_db)
    return "successfully updated"


@app.delete(path='/user/delete/{user_id}')
async def User_delete(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    if user is None:
        return "user not found"
    db.delete(user)
    db.commit()
    return ' successfully deleted'
    
    
@app.post(path='/login/')
async def User_Login(
    data: LoginSchema,
    db: Session = Depends(get_db)
):
    user = authentificate(data, db)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    token = create_access_token({'sub': user.username})

    return {
        'status': 'ok',
        'token': token,
        'message': 'successfully logged in'
    }

def authentificate(data: LoginSchema, db: Session):
    user = db.query(models.User).filter(
        models.User.username == data.username
    ).first()

    if not user:
        return None

    if not check_password(data.password, user.password):
        return None

    return user

def get_user(token: str,db:Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get('sub')

        if not username:
            return None

        user = db.query(models.User).filter(
            models.User.username == username
        ).first()
        return user

    except JWTError:
        return None
@app.get(path='/about_me/')
async def About_me(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    user = get_user(token, db)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    return user    