from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import *

def get_username(username:str,db:Session):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return None
    return user