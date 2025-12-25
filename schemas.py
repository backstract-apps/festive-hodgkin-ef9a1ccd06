from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Repositories(BaseModel):
    name: Optional[str]=None
    source_url: Optional[str]=None
    ingestion_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRepositories(BaseModel):
    name: Optional[str]=None
    source_url: Optional[str]=None
    ingestion_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DocumentChunks(BaseModel):
    repository_id: Optional[int]=None
    file_path: Optional[str]=None
    language: Optional[str]=None
    page_rank_score: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadDocumentChunks(BaseModel):
    repository_id: Optional[int]=None
    file_path: Optional[str]=None
    language: Optional[str]=None
    page_rank_score: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Conversations(BaseModel):
    user_id: Optional[int]=None
    query: Optional[str]=None
    token_count_used: Optional[int]=None
    temperature_setting: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadConversations(BaseModel):
    user_id: Optional[int]=None
    query: Optional[str]=None
    token_count_used: Optional[int]=None
    temperature_setting: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Configurations(BaseModel):
    param_key: Optional[str]=None
    param_value: Optional[str]=None
    is_public_setting: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadConfigurations(BaseModel):
    param_key: Optional[str]=None
    param_value: Optional[str]=None
    is_public_setting: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostConversations(BaseModel):
    user_id: Optional[int]=None
    query: Optional[str]=None
    token_count_used: Optional[int]=None
    temperature_setting: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    query: Optional[str]=None
    token_count_used: Optional[int]=None
    temperature_setting: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRepositories(BaseModel):
    name: Optional[str]=None
    source_url: Optional[str]=None
    ingestion_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDocumentChunks(BaseModel):
    repository_id: Optional[int]=None
    file_path: Optional[str]=None
    language: Optional[str]=None
    page_rank_score: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentChunksId(BaseModel):
    id: int = Field(...)
    repository_id: Optional[int]=None
    file_path: Optional[str]=None
    language: Optional[str]=None
    page_rank_score: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConfigurations(BaseModel):
    param_key: Optional[str]=None
    param_value: Optional[str]=None
    is_public_setting: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRepositoriesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    source_url: Optional[str]=None
    ingestion_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConfigurationsId(BaseModel):
    id: int = Field(...)
    param_key: Optional[str]=None
    param_value: Optional[str]=None
    is_public_setting: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetConversationsIdQueryParams(BaseModel):
    """Query parameter validation for get_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConversationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRepositoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_repositories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDocumentChunksIdQueryParams(BaseModel):
    """Query parameter validation for get_document_chunks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentChunksIdQueryParams(BaseModel):
    """Query parameter validation for delete_document_chunks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConfigurationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_configurations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRepositoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_repositories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConfigurationsIdQueryParams(BaseModel):
    """Query parameter validation for get_configurations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
