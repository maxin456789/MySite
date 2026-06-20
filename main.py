from fastapi import FastAPI
import uvicorn
from routers.main_pages_html import router as main_pages_routers
from routers.books import router as books_routers
from routers.html_book import router as books_html_routers
from routers.tools_site import router as tools_routers

app = FastAPI()
app.include_router(main_pages_routers, tags=["Main_pages"])
app.include_router(books_routers, tags=["Books"], prefix="/api/v0/books")
app.include_router(tools_routers, tags=["Tools"], prefix="/api/v0/tools")
app.include_router(books_html_routers, tags=["Books_HTML"], prefix="/books")



if __name__ == '__main__':
    uvicorn.run('main:app', host='0.0.0.0', port=8000, reload=True)