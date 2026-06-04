from fastapi import APIRouter, Query, HTTPException, status, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from schemas.books import Book, book_list


router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def html_books(
        request: Request,
        year: int = Query(None, description="Автор книги"),
        title: str = Query(None, description="Название книги"),
):
    """Получить список Книг."""
    result = book_list

    if title is not None:
        result = [book for book in result if book.title == title]
    if year is not None:
        result = [book for book in result if book.year == year]


    context = {
        "books": result,
        "title": "Список книг"
    }

    return templates.TemplateResponse(request, "books/books_list.html", context=context)




@router.get("/{book_id}/", response_class=HTMLResponse, name="html_book_det")
async def html_book_detail(request: Request, book_id: int):
    """Получить детальную информацию о фильме."""
    book_id -= 1

    if book_id < 0 or book_id >= len(book_list):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    context = {
       "book": book_list[book_id]
    }

    return templates.TemplateResponse(request, 'books/book_info.html', context=context)
