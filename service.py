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


async def get_conversations_id(db: Session, id: int):

    query = db.query(models.Conversations)
    query = query.filter(and_(models.Conversations.id == id))

    conversations_one = query.first()

    conversations_one = (
        (
            conversations_one.to_dict()
            if hasattr(conversations_one, "to_dict")
            else vars(conversations_one)
        )
        if conversations_one
        else conversations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_one": conversations_one},
    }
    return res


async def post_conversations(db: Session, raw_data: schemas.PostConversations):
    user_id: int = raw_data.user_id
    query: str = raw_data.query
    token_count_used: int = raw_data.token_count_used
    temperature_setting: float = raw_data.temperature_setting
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "query": query,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "token_count_used": token_count_used,
        "temperature_setting": temperature_setting,
    }
    new_conversations = models.Conversations(**record_to_be_added)
    db.add(new_conversations)
    db.commit()
    # db.refresh(new_conversations)
    conversations_inserted_record = new_conversations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_inserted_record": conversations_inserted_record},
    }
    return res


async def put_conversations_id(db: Session, raw_data: schemas.PutConversationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    query: str = raw_data.query
    token_count_used: int = raw_data.token_count_used
    temperature_setting: float = raw_data.temperature_setting
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Conversations)
    query = query.filter(and_(models.Conversations.id == id))
    conversations_edited_record = query.first()

    if conversations_edited_record:
        for key, value in {
            "id": id,
            "query": query,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "token_count_used": token_count_used,
            "temperature_setting": temperature_setting,
        }.items():
            setattr(conversations_edited_record, key, value)

        db.commit()

        # db.refresh(conversations_edited_record)

        conversations_edited_record = (
            conversations_edited_record.to_dict()
            if hasattr(conversations_edited_record, "to_dict")
            else vars(conversations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_edited_record": conversations_edited_record},
    }
    return res


async def delete_conversations_id(db: Session, id: int):

    query = db.query(models.Conversations)
    query = query.filter(and_(models.Conversations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        conversations_deleted = record_to_delete.to_dict()
    else:
        conversations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_deleted": conversations_deleted},
    }
    return res


async def get_repositories(db: Session):

    query = db.query(models.Repositories)

    repositories_all = query.all()
    repositories_all = (
        [new_data.to_dict() for new_data in repositories_all]
        if repositories_all
        else repositories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repositories_all": repositories_all},
    }
    return res


async def post_repositories(db: Session, raw_data: schemas.PostRepositories):
    name: str = raw_data.name
    source_url: str = raw_data.source_url
    ingestion_status: str = raw_data.ingestion_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "source_url": source_url,
        "created_at_dt": created_at_dt,
        "ingestion_status": ingestion_status,
    }
    new_repositories = models.Repositories(**record_to_be_added)
    db.add(new_repositories)
    db.commit()
    # db.refresh(new_repositories)
    repositories_inserted_record = new_repositories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repositories_inserted_record": repositories_inserted_record},
    }
    return res


async def get_conversations(db: Session):

    query = db.query(models.Conversations)

    conversations_all = query.all()
    conversations_all = (
        [new_data.to_dict() for new_data in conversations_all]
        if conversations_all
        else conversations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_all": conversations_all},
    }
    return res


async def delete_repositories_id(db: Session, id: int):

    query = db.query(models.Repositories)
    query = query.filter(and_(models.Repositories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        repositories_deleted = record_to_delete.to_dict()
    else:
        repositories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repositories_deleted": repositories_deleted},
    }
    return res


async def get_document_chunks_id(db: Session, id: int):

    query = db.query(models.DocumentChunks)
    query = query.filter(and_(models.DocumentChunks.id == id))

    document_chunks_one = query.first()

    document_chunks_one = (
        (
            document_chunks_one.to_dict()
            if hasattr(document_chunks_one, "to_dict")
            else vars(document_chunks_one)
        )
        if document_chunks_one
        else document_chunks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"document_chunks_one": document_chunks_one},
    }
    return res


async def post_document_chunks(db: Session, raw_data: schemas.PostDocumentChunks):
    repository_id: int = raw_data.repository_id
    file_path: str = raw_data.file_path
    language: str = raw_data.language
    page_rank_score: float = raw_data.page_rank_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "language": language,
        "file_path": file_path,
        "created_at_dt": created_at_dt,
        "repository_id": repository_id,
        "page_rank_score": page_rank_score,
    }
    new_document_chunks = models.DocumentChunks(**record_to_be_added)
    db.add(new_document_chunks)
    db.commit()
    # db.refresh(new_document_chunks)
    document_chunks_inserted_record = new_document_chunks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"document_chunks_inserted_record": document_chunks_inserted_record},
    }
    return res


async def put_document_chunks_id(db: Session, raw_data: schemas.PutDocumentChunksId):
    id: int = raw_data.id
    repository_id: int = raw_data.repository_id
    file_path: str = raw_data.file_path
    language: str = raw_data.language
    page_rank_score: float = raw_data.page_rank_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DocumentChunks)
    query = query.filter(and_(models.DocumentChunks.id == id))
    document_chunks_edited_record = query.first()

    if document_chunks_edited_record:
        for key, value in {
            "id": id,
            "language": language,
            "file_path": file_path,
            "created_at_dt": created_at_dt,
            "repository_id": repository_id,
            "page_rank_score": page_rank_score,
        }.items():
            setattr(document_chunks_edited_record, key, value)

        db.commit()

        # db.refresh(document_chunks_edited_record)

        document_chunks_edited_record = (
            document_chunks_edited_record.to_dict()
            if hasattr(document_chunks_edited_record, "to_dict")
            else vars(document_chunks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"document_chunks_edited_record": document_chunks_edited_record},
    }
    return res


async def delete_document_chunks_id(db: Session, id: int):

    query = db.query(models.DocumentChunks)
    query = query.filter(and_(models.DocumentChunks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        document_chunks_deleted = record_to_delete.to_dict()
    else:
        document_chunks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"document_chunks_deleted": document_chunks_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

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


async def get_configurations(db: Session):

    query = db.query(models.Configurations)

    configurations_all = query.all()
    configurations_all = (
        [new_data.to_dict() for new_data in configurations_all]
        if configurations_all
        else configurations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"configurations_all": configurations_all},
    }
    return res


async def post_configurations(db: Session, raw_data: schemas.PostConfigurations):
    param_key: str = raw_data.param_key
    param_value: str = raw_data.param_value
    is_public_setting: int = raw_data.is_public_setting
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "param_key": param_key,
        "param_value": param_value,
        "created_at_dt": created_at_dt,
        "is_public_setting": is_public_setting,
    }
    new_configurations = models.Configurations(**record_to_be_added)
    db.add(new_configurations)
    db.commit()
    # db.refresh(new_configurations)
    configurations_inserted_record = new_configurations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"configurations_inserted_record": configurations_inserted_record},
    }
    return res


async def delete_configurations_id(db: Session, id: int):

    query = db.query(models.Configurations)
    query = query.filter(and_(models.Configurations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        configurations_deleted = record_to_delete.to_dict()
    else:
        configurations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"configurations_deleted": configurations_deleted},
    }
    return res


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


async def get_users_id(db: Session, id: int):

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


async def get_document_chunks(db: Session):

    query = db.query(models.DocumentChunks)

    document_chunks_all = query.all()
    document_chunks_all = (
        [new_data.to_dict() for new_data in document_chunks_all]
        if document_chunks_all
        else document_chunks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"document_chunks_all": document_chunks_all},
    }
    return res


async def get_repositories_id(db: Session, id: int):

    query = db.query(models.Repositories)
    query = query.filter(and_(models.Repositories.id == id))

    repositories_one = query.first()

    repositories_one = (
        (
            repositories_one.to_dict()
            if hasattr(repositories_one, "to_dict")
            else vars(repositories_one)
        )
        if repositories_one
        else repositories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repositories_one": repositories_one},
    }
    return res


async def put_repositories_id(db: Session, raw_data: schemas.PutRepositoriesId):
    id: int = raw_data.id
    name: str = raw_data.name
    source_url: str = raw_data.source_url
    ingestion_status: str = raw_data.ingestion_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Repositories)
    query = query.filter(and_(models.Repositories.id == id))
    repositories_edited_record = query.first()

    if repositories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "source_url": source_url,
            "created_at_dt": created_at_dt,
            "ingestion_status": ingestion_status,
        }.items():
            setattr(repositories_edited_record, key, value)

        db.commit()

        # db.refresh(repositories_edited_record)

        repositories_edited_record = (
            repositories_edited_record.to_dict()
            if hasattr(repositories_edited_record, "to_dict")
            else vars(repositories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repositories_edited_record": repositories_edited_record},
    }
    return res


async def get_configurations_id(db: Session, id: int):

    query = db.query(models.Configurations)
    query = query.filter(and_(models.Configurations.id == id))

    configurations_one = query.first()

    configurations_one = (
        (
            configurations_one.to_dict()
            if hasattr(configurations_one, "to_dict")
            else vars(configurations_one)
        )
        if configurations_one
        else configurations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"configurations_one": configurations_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def put_configurations_id(db: Session, raw_data: schemas.PutConfigurationsId):
    id: int = raw_data.id
    param_key: str = raw_data.param_key
    param_value: str = raw_data.param_value
    is_public_setting: int = raw_data.is_public_setting
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Configurations)
    query = query.filter(and_(models.Configurations.id == id))
    configurations_edited_record = query.first()

    if configurations_edited_record:
        for key, value in {
            "id": id,
            "param_key": param_key,
            "param_value": param_value,
            "created_at_dt": created_at_dt,
            "is_public_setting": is_public_setting,
        }.items():
            setattr(configurations_edited_record, key, value)

        db.commit()

        # db.refresh(configurations_edited_record)

        configurations_edited_record = (
            configurations_edited_record.to_dict()
            if hasattr(configurations_edited_record, "to_dict")
            else vars(configurations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"configurations_edited_record": configurations_edited_record},
    }
    return res
