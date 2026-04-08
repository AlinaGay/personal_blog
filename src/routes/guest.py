from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from src import articles

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    all_articles = articles.load_all()
    return templates.TemplateResponse(
        request, "guest/home.html", {"articles": all_articles}
    )


@router.get("/article/{slug}", response_class=HTMLResponse)
async def read_article(request: Request, slug: str):
    article = articles.load_by_slug(slug)
    if article is None:
        return templates.TemplateResponse(
            request, "guest/404.html", status_code=404
        )
    return templates.TemplateResponse(
        request, "guest/article.html", {"article": article}
    )
