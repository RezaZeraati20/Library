from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    Book_Title = Column(String, unique=True, index=True)
    Writer = Column(String)
    completed = Column(Boolean)