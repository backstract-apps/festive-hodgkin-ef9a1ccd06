from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Repositories(Base):
    __tablename__ = 'repositories'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    source_url = Column(String, primary_key=False )
    ingestion_status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class DocumentChunks(Base):
    __tablename__ = 'document_chunks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    repository_id = Column(Integer, primary_key=False )
    file_path = Column(String, primary_key=False )
    language = Column(String, primary_key=False )
    page_rank_score = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Conversations(Base):
    __tablename__ = 'conversations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    query = Column(String, primary_key=False )
    token_count_used = Column(Integer, primary_key=False )
    temperature_setting = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Configurations(Base):
    __tablename__ = 'configurations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    param_key = Column(String, primary_key=False )
    param_value = Column(String, primary_key=False )
    is_public_setting = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


