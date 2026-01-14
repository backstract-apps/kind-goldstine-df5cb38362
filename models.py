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




class ContactSubmissions(Base):
    __tablename__ = 'contact_submissions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    subject = Column(String, primary_key=False, autoincrement=True )
    message = Column(Text, primary_key=False, autoincrement=True )
    submitted_at = Column(DateTime, primary_key=False, autoincrement=True )


class MaysonRequestLogger(Base):
    __tablename__ = 'mayson_request_logger'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ts_utc = Column(DateTime, primary_key=False, autoincrement=True )
    method = Column(Text, primary_key=False, autoincrement=True )
    path = Column(Text, primary_key=False, autoincrement=True )
    status_code = Column(Integer, primary_key=False )
    duration_ms = Column(Float, primary_key=False, autoincrement=True )
    client_ip = Column(Text, primary_key=False, autoincrement=True )
    user_agent = Column(Text, primary_key=False, autoincrement=True )
    content_length = Column(Integer, primary_key=False )
    style = Column(Text, primary_key=False, autoincrement=True )
    message = Column(Text, primary_key=False, autoincrement=True )


class Test(Base):
    __tablename__ = 'test'
    id = Column(Integer, primary_key=True, autoincrement=True )
    test2 = Column(DateTime, primary_key=False, autoincrement=True )
    test3 = Column(DateTime, primary_key=False, autoincrement=True )
    test4 = Column(String, primary_key=False, autoincrement=True )
    test5 = Column(Integer, primary_key=False )
    test6 = Column(Float, primary_key=False, autoincrement=True )
    test8 = Column(Text, primary_key=False, autoincrement=True )
    test9 = Column(LargeBinary, primary_key=False, autoincrement=True )
    test10 = Column(Integer, primary_key=False )
    test11 = Column(String, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    password = Column(String, primary_key=False, autoincrement=True )
    updated_at = Column(DateTime, primary_key=False, autoincrement=True )
    age = Column(Integer, primary_key=False )
    file_data = Column(LargeBinary, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )
    is_active = Column(Integer, primary_key=False )
    description = Column(Text, primary_key=False, autoincrement=True )
    rating = Column(Float, primary_key=False, autoincrement=True )
    reference_id = Column(String, primary_key=False, autoincrement=True )


