from fastapi import APIRouter, Query, HTTPException, status, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from schemas.books import Book, book_list


router = APIRouter()
templates = Jinja2Templates(directory="templates")



@router.get("/")
async def root():
    return {"message": "Hello World"}


@router.get("/about/{about_id}/author/{author_id}/")
async def about(about_id: str, author_id: int):
    print(about_id)
    print(type(about_id))
    print(author_id)
    print(type(author_id))
    return {"message": f"About us  {about_id}, {author_id}"}


@router.get("/contact/")
async def contact(
    name: str = Query(None, description="Name of contact"),
    age: int = Query(None, description="Age of contact"),
):
    print(name)
    print(type(name))
    print(age)
    print(type(age))
    return {"message": f"Contact {name} {age}"}