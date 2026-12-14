# Define the shared base class for all database ORM models.

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass