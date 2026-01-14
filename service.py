from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
import asyncio
import threading
import time


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: Union[int, float] = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    updated_at: datetime.datetime = raw_data.updated_at
    age: Union[int, float] = raw_data.age
    file_data: str = raw_data.file_data
    created_at: datetime.datetime = raw_data.created_at
    is_active: str = raw_data.is_active
    description: str = raw_data.description
    rating: str = raw_data.rating
    reference_id: str = raw_data.reference_id

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "email": email,
            "rating": rating,
            "password": password,
            "username": username,
            "file_data": file_data,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "reference_id": reference_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    updated_at: str = convert_to_datetime(raw_data.updated_at)
    age: Union[int, float] = raw_data.age
    file_data: str = raw_data.file_data
    created_at: str = convert_to_datetime(raw_data.created_at)
    is_active: str = raw_data.is_active
    description: str = raw_data.description
    rating: str = raw_data.rating
    reference_id: str = raw_data.reference_id

    record_to_be_added = {
        "age": age,
        "email": email,
        "rating": rating,
        "password": password,
        "username": username,
        "file_data": file_data,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "reference_id": reference_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    async def _delayed_func():
        await asyncio.sleep(5)
        db = SessionLocal()
        try:

            try:
                print("Hello")
            except HTTPException:
                raise
            except Exception as e:
                raise HTTPException(500, str(e))

        finally:
            db.close()

    _thread = threading.Thread(target=_interval_func, daemon=True)
    _thread.start()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res
