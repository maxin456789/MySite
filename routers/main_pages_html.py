from fastapi import APIRouter, Query, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse(request, "index.html", {"title": 'Главная страница'})


@router.get("/about/", response_class=HTMLResponse)
async def about(request: Request):

    # return {"message": f"About us  {about_id}, {author_id}"}
    return templates.TemplateResponse(request, "about_us.html", {"title": 'Cтраница о нас'})