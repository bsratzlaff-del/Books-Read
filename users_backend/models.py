#how to structure table look in postgresql for users_database database
from .database import Base
from sqlalchemy import Column, Integer, String, Date, ForeignKey, Enum, func, DateTime
from pydantic import BaseModel, ConfigDict
from datetime import date
import enum

class User_Info(Base):
    __tablename__= "user_info"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, nullable=False, index=True, unique=True)
    hashed_password = Column(String, nullable=False)
    birth_date= Column(Date, nullable=True)

class User_Info(BaseModel):
    id: int
    email: str
    hashed_password: str
    birth_date: date | None = None

    model_config = ConfigDict(from_attributes=True)

class ReadingStatus(str, enum.Enum):
    want_to_read = "want_to_read"
    reading= "reading"
    finished= "finished"


class User_Books(Base):
    __tablename__= "user_books"
    id = Column(Integer, primary_key=True, index=True)
    user_id= Column(Integer, ForeignKey("User_Info.id"), nullable=False, index=True)
    isbn= Column(String)
    title= Column(String, nullable=False)
    author_name= Column(String)
    status= Column(Enum(ReadingStatus), nullable=False, default=ReadingStatus.want_to_read)
    date_started= Column(Date, nullable=True)
    date_finished= Column(Date, nullable= True)
    date_added= Column(DateTime(timezone=True), server_default=func.now())

class User_Books(BaseModel):
    id: int
    user_id: int
    isbn: str
    title: str
    author_name: str

    model_config = ConfigDict(from_attributes=True)


