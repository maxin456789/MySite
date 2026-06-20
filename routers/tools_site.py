from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel
from schemas.books import Book, book_list
router = APIRouter()




@router.get("/ping/", )
async def ping():
    return 'HTTP-200 {"message": "pong"}'






