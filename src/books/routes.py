from fastapi import FastAPI,status,APIRouter
from src.books.book_data import books
from src.books.schemas import Book,Updated_Book_Model
from fastapi.exceptions import HTTPException
from typing import List



book_router=APIRouter()



@book_router.get('/',response_model=List[Book])
async def get_all_books():
    return books


@book_router.post('/',status_code=status.HTTP_201_CREATED)
async def create_a_book(book_data:Book)->dict:
    new_book=book_data.model_dump()
    books.append(new_book)
    return new_book


@book_router.get("/{book_id}")
async def get_book(book_id:int)->dict:
    for book in books:
        if book["id"]==book_id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")


@book_router.patch('/{book_id}')
async def update_book(book_id:int,Updated_book_data:Updated_Book_Model)->dict:
    for book in books:
        if book["id"]==book_id:
            book["title"]=Updated_book_data.title
            book["author"]=Updated_book_data.author
            book["publisher"]=Updated_book_data.publisher
            book["published_date"]=Updated_book_data.published_date
            book["page_count"]=Updated_book_data.page_count
            book["language"]=Updated_book_data.language
            return book
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")


@book_router.delete('/{book_id}')
async def delete_book(book_id:int)->dict:
    for book in books:
        if book["id"]==book_id:
            books.remove(book)
            return {}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
