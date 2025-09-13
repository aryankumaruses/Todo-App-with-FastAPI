from pydantic import BaseModel
from typing import Literal
from enum import Enum
from datetime import date

class UserSchema(BaseModel):
    
    id:int
    name:str
    username:str
    mobile:str
    
#Helper class
class PriorityEnum(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"
    urgent = "urgent"
    
class TodoSchema(BaseModel):
    id:int
    title:str
    description:str
    priority:PriorityEnum
    start_date:date
    end_date:date
    user_id:int