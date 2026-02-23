from pydantic import BaseModel

class Add_Book(BaseModel):
    Book_Title: str
    Writer: str
    completed: bool

class BookResponse(BaseModel):
    id: int
    Book_Title: str
    Writer: str
    completed: bool
class update_book(BaseModel):
    Book_Title: str
    Writer: str
    completed: bool

    class Config:
        orm_mode = True