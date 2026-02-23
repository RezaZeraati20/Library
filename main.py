from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from fastapi import Query
from database import engine,SessionLocal,Base
from models import Book
from schemas import Add_Book,BookResponse, update_book,Config

# ایجاد جداول در دیتابیس اگر قبلاً ساخته نشده باشن
Base.metadata.create_all(bind=engine)

app = FastAPI()

#برای اتصال به دیتابیس و مدیریت session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
#اضافه کردن کتاب جدید
@app.post("/add-book", response_model=BookResponse)
def add_book(book: Add_Book, db: Session = Depends(get_db)):

    existing_book = db.query(Book).filter(Book.Book_Title == book.Book_Title).first()
    # اگر کتاب با همون عنوان وجود داشت، خطا می‌ده
    if existing_book:
        raise HTTPException(status_code=400, detail="Book Title Already Exists")
    if existing_book:
        raise HTTPException(status_code=400, detail="Book Title Already Exists")

    new_book = Book(
        Book_Title=book.Book_Title,
        Writer=book.Writer,
        completed=book.completed
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

#نشان دادن کتابهای موجود
@app.get("books/", response_model=List[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return db.query(Book).all()

#حذف کتاب
@app.delete("/delete-book")
def delete_book(id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book Not Found")
    db.delete(book)
    db.commit()
    return {"message": f"Book '{book.Book_Title}' Deleted Successfully"}

#اپدیت کردن کتاب
@app.put("books/{book_id}", response_model=BookResponse)
def update_book(book_id: int,book:update, db: Session = Depends(get_db)):
    existing_book = db.query(Book).filter(Book.id == book_id).first()
    if not existing_book:
        raise HTTPException(status_code=404, detail="Book Not Found")
    existing_book.Book_Title = book.Book_Title
    existing_book.Writer = book.Writer
    existing_book.completed = book.completed
    db.commit()
    db.refresh(existing_book)
    return existing_book

#برای تبدیل وضعیت کتاب به True
@app.patch("books/{book_id}/complete", response_model=BookResponse)
def mark_complete(book_id: int, db: Session = Depends(get_db)):
    existing_book = db.query(Book).filter(Book.id == book_id).first()
    if not existing_book:
        raise HTTPException(status_code=404, detail="Book Not Found")
    existing_book.completed =True
    db.commit()
    db.refresh(existing_book)
    return existing_book
#فیلتر کردن کتاب‌ها بر اساس وضعیت تکمیل
@app.get("books/filter", response_model=List[BookResponse])
def filter_books(completed:bool=Query(...), db: Session = Depends(get_db)):
    books = db.query(Book).filter(Book.completed==completed).all()
    return books
