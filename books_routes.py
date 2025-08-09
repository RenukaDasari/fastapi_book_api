from fastapi import APIRouter, HTTPException 
from models import Book
from database import books

router = APIRouter()

# Get all books
@router.get("/books")
def get_books():
    return books

# Get book by ID
@router.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")



# Create a new book
@router.post("/books")
def create_book(book: Book):
    # Check if ID already exists
    for existing_book in books:
        if existing_book["id"] == book.id:
            raise HTTPException(status_code=400, detail="Book ID already exists")
    
    # Convert Book object to dict and add
    books.append(book.dict())
    return book

# Update a book by ID
@router.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for index, existing_book in enumerate(books):
        if existing_book["id"] == book_id:
            books[index] = updated_book.dict()
            return {"message": "Book updated successfully", "book": updated_book}
    
    raise HTTPException(status_code=404, detail="Book not found")

@router.delete("/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")