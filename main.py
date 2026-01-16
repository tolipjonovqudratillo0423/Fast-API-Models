from fastapi import FastAPI, Path
from typing import Annotated,Union

from database import Base,engine
import models

app = FastAPI(title='My First API')
Base.metadata.create_all(bind = engine)


@app.get(path='users/{user_id}/')
async def fisrt_view(user_id: Annotated[int, Path(ge=9)]):
    return {'message':'My first api ','user_id':user_id}

@app.get(path='/student/{user_id}')
async def Second_view(user_id: Annotated[int,Path(ge=0)],course:Union[str,None]= None,year:Union[int,None]= None):
    return {'message':'My second api ',
            'user_id':user_id,
            'year':year,
            'course':course}