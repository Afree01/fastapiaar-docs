"""Situs dokumentasi: setiap file .md di content/docs menjadi satu halaman."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from app.core.markdown import (
    adjacent_markdown_pages,
    group_markdown_pages,
    list_markdown_pages,
    load_markdown_page,
)
from app.core.views import view

router = APIRouter(prefix="/panduan")

CONTENT_DIR = "content/docs"
GITHUB_URL = "https://github.com/Afree01/fastapiaar"


@router.get("")
async def index():
    pages = list_markdown_pages(CONTENT_DIR)
    return RedirectResponse(f"/panduan/{pages[0].slug}" if pages else "/")


@router.get("/{slug:path}", response_class=HTMLResponse)
async def page(request: Request, slug: str):
    doc = load_markdown_page(CONTENT_DIR, slug, not_found="Halaman panduan tidak ditemukan")
    pages = list_markdown_pages(CONTENT_DIR)
    previous, following = adjacent_markdown_pages(pages, slug)

    return view(
        request,
        "guide/page.html",
        {
            "doc": doc,
            "slug": slug,
            "groups": group_markdown_pages(pages),
            "previous": previous,
            "next": following,
            "github_url": GITHUB_URL,
        },
    )
