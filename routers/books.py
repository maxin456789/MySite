from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel
from schemas.books import Book, book_list
router = APIRouter()




@router.get("/", response_model=list[Book])
async def books(
        year: int = Query(None, description="Автор книги"),
        title: str = Query(None, description="Название книги"),
):
    """Получить список Книг."""
    result = book_list

    if title is not None:
        result = [book for book in result if book.title == title]
    if year is not None:
        result = [book for book in result if book.year == year]

    return result


@router.get("/{book_id}/", response_model=Book)
async def book_details(book_id: int):
    """Получить детальную информацию о Книге."""
    book_id -= 1

    if book_id < 0 or book_id >= len(book_list):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    return book_list[book_id]



@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def book_create(book: Book):
    """Добавить Книгу."""
    for m in book_list:
        if m.title == book.title and m.year == book.year:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Такая книга уже есть")

    book_list.append(book)

    return book


@router.put("/{book_id}/", response_model=Book)
async def book_update(book_id: int, book: Book):
    """Обновить Книгу."""
    book_id -= 1

    if book_id < 0 or book_id >= len(book_list):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    book_list[book_id].title = book.title
    book_list[book_id].year = book.year

    return book_list[book_id]


@router.delete("/{book_id}/")
async def book_update(book_id: int):
    """Удалить Книгу."""
    book_id -= 1
    if book_id < 0 or book_id >= len(book_list):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    result = book_list.pop(book_id)
    return {'message': f'Книга {result.title} был удален'}
