from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None


class ReadContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class Test(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[Union[int, float]]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None


class ReadTest(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[Union[int, float]]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[Union[int, float]]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[Union[int, float]]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Any = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[Any]=None
    age: Optional[Any]=None
    file_data: Optional[str]=None
    created_at: Optional[Any]=None
    is_active: Optional[str]=None
    description: Optional[str]=None
    rating: Optional[str]=None
    reference_id: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[str]=None
    age: Optional[Any]=None
    file_data: Optional[str]=None
    created_at: Optional[str]=None
    is_active: Optional[str]=None
    description: Optional[str]=None
    rating: Optional[str]=None
    reference_id: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
