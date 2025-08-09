from fastapi import FastAPI
from routes.books_routes import router as book_router
app=FastAPI(title="Book Management API")
app.include_router(book_router)

#uvicorn main:app --reload
#http://127.0.0.1:8000/books
#http://127.0.0.1:8000/docs