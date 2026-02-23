A RESTful Library Management API built with FastAPI and SQLAlchemy.
It supports full CRUD operations for managing books and uses SQLite for data persistence.



## 🗄 Database

The SQLite database file (`books.db`) is not included in this repository.

The database will be created automatically when you run the project for the first time.


## 🛠 Technologies Used
- **FastAPI**: Web framework for building APIs with Python 3.6+.
- **SQLAlchemy**: ORM for database operations.
- **SQLite**: Lightweight relational database.
- **Pydantic**: Data validation and serialization.
- **Uvicorn**: ASGI server for running the FastAPI app.

## 🌐 Available Endpoints

- **POST** `/add-book`  
  Adds a new book to the database.

- **GET** `/books`  
  Retrieves all books in the database.

- **DELETE** `/delete-book?id={book_id}`  
  Deletes a book by its ID.

- **PUT** `/books/{book_id}`  
  Updates a book's information by its ID.

- **PATCH** `/books/{book_id}/complete`  
  Marks a book as completed.

- **GET** `/books/filter?completed=true|false`  
  Filters books based on their completion status (True or False).


Run the application:
python -m uvicorn app.main:app --reload