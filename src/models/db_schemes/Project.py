from ast import alias
from operator import le

from bson.objectid import ObjectId
from typing import Optional
from Pydantic import BaseModel,Field,validator


class Project(BaseModel):
    id: Optional[ObjectId] =Field(None,alias="_id")
    project_id:str=Field(..., min_length=1)
    
    @validator('project_id')
    def validate_project_id(cls,value):
        if not value.isalnum():
            raise ValueError("project_id must be alphnumeric")
        return value
    
    class Config:
        arbitrary_types_allowed=True