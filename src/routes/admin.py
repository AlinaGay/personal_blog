from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from src import articles, auth
from src.utils import now_iso, unique_slug

router = APIRouter(prefix="/admin")
templates = Jinja2Templates(directory="templates")


def _check_auth(request: Request) -> RedirectResponse | None:
    """Return a redirect to login if not authenticated, else None."""
    token = request.cookies.get(auth.SESSION_COOKIE)
    if token is None or token not in auth._active_sessions:
        return RedirectResponse(url="/admin/login", status_code=303)
    return None


# --- Login / Logout ---


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(
        request, "admin/login.html", {"error": None}
    )


@router.post("/login")
async def login_submit(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    if not auth.verify_credentials(username, password):
        return templates.TemplateResponse(
            request,
            "admin/login.html",
            {"error": "Invalid username or password."},
            status_code=401,
        )
    token = auth.create_session()
    response = RedirectResponse(url="/admin/", status_code=303)
    response.set_cookie(
        key=auth.SESSION_COOKIE,
        value=token,
        httponly=True,
        samesite="lax",
    )
    return response


@router.get("/logout")
async def logout(request: Request):
    token = request.cookies.get(auth.SESSION_COOKIE)
    if token:
        auth.destroy_session(token)
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie(auth.SESSION_COOKIE)
    return response


# --- Dashboard ---


@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    redirect = _check_auth(request)
    if redirect:
        return redirect
    all_articles = articles.load_all()
    return templates.TemplateResponse(
        request, "admin/dashboard.html", {"articles": all_articles}
    )


# --- Create Article ---


@router.get("/new", response_class=HTMLResponse)
async def new_article_form(request: Request):
    redirect = _check_auth(request)
    if redirect:
        return redirect
    return templates.TemplateResponse(
        request,
        "admin/editor.html",
        {"mode": "create", "article": {"title": "", "body": ""}, "error": None},
    )


@router.post("/new")
async def new_article_submit(
    request: Request,
    title: str = Form(default=""),
    body: str = Form(default=""),
):
    redirect = _check_auth(request)
    if redirect:
        return redirect

    title = title.strip()
    body = body.strip()

    if not title or not body:
        return templates.TemplateResponse(
            request,
            "admin/editor.html",
            {
                "mode": "create",
                "article": {"title": title, "body": body},
                "error": "Title and body are required.",
            },
        )

    slug = unique_slug(title, articles.all_slugs())
    now = now_iso()
    article = {
        "title": title,
        "slug": slug,
        "body": body,
        "author": auth.ADMIN_USERNAME,
        "created_at": now,
        "updated_at": now,
    }
    articles.save(article)
    return RedirectResponse(url="/admin/", status_code=303)


# --- Edit Article ---


@router.get("/edit/{slug}", response_class=HTMLResponse)
async def edit_article_form(request: Request, slug: str):
    redirect = _check_auth(request)
    if redirect:
        return redirect
    article = articles.load_by_slug(slug)
    if article is None:
        return templates.TemplateResponse(
            request, "guest/404.html", status_code=404
        )
    return templates.TemplateResponse(
        request,
        "admin/editor.html",
        {"mode": "edit", "article": article, "error": None},
    )


@router.post("/edit/{slug}")
async def edit_article_submit(
    request: Request,
    slug: str,
    title: str = Form(default=""),
    body: str = Form(default=""),
):
    redirect = _check_auth(request)
    if redirect:
        return redirect

    article = articles.load_by_slug(slug)
    if article is None:
        return templates.TemplateResponse(
            request, "guest/404.html", status_code=404
        )

    title = title.strip()
    body = body.strip()

    if not title or not body:
        return templates.TemplateResponse(
            request,
            "admin/editor.html",
            {
                "mode": "edit",
                "article": {"title": title, "body": body, "slug": slug},
                "error": "Title and body are required.",
            },
        )

    article["title"] = title
    article["body"] = body
    article["updated_at"] = now_iso()
    articles.save(article)
    return RedirectResponse(url="/admin/", status_code=303)


# --- Delete Article ---


@router.get("/delete/{slug}", response_class=HTMLResponse)
async def delete_article_confirm(request: Request, slug: str):
    redirect = _check_auth(request)
    if redirect:
        return redirect
    article = articles.load_by_slug(slug)
    if article is None:
        return templates.TemplateResponse(
            request, "guest/404.html", status_code=404
        )
    return templates.TemplateResponse(
        request, "admin/confirm_delete.html", {"article": article}
    )


@router.post("/delete/{slug}")
async def delete_article_submit(request: Request, slug: str):
    redirect = _check_auth(request)
    if redirect:
        return redirect
    articles.delete(slug)
    return RedirectResponse(url="/admin/", status_code=303)
