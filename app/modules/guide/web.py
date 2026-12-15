"""Situs dokumentasi: setiap file .md di content/docs menjadi satu halaman."""

from dataclasses import dataclass

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from app.core.markdown import MarkdownPage, list_markdown_pages, load_markdown_page
from app.core.views import view

router = APIRouter(prefix="/panduan")

CONTENT_DIR = "content/docs"
GITHUB_URL = "https://github.com/Afree01/fastapiaar"


@dataclass
class NavGroup:
    name: str
    pages: list[MarkdownPage]


def navigation(pages: list[MarkdownPage]) -> list[NavGroup]:
    """Kelompokkan halaman menurut `group` di front matter, urutan tetap mengikuti `order`."""
    groups: list[NavGroup] = []
    for page in pages:
        name = page.meta.get("group", "Lainnya")
        if not groups or groups[-1].name != name:
            groups.append(NavGroup(name, []))
        groups[-1].pages.append(page)
    return groups


@router.get("")
async def index():
    pages = list_markdown_pages(CONTENT_DIR)
    return RedirectResponse(f"/panduan/{pages[0].slug}" if pages else "/")


@router.get("/{slug:path}", response_class=HTMLResponse)
async def page(request: Request, slug: str):
    doc = load_markdown_page(CONTENT_DIR, slug, not_found="Halaman panduan tidak ditemukan")
    pages = list_markdown_pages(CONTENT_DIR)

    slugs = [p.slug for p in pages]
    position = slugs.index(slug) if slug in slugs else -1
    previous = pages[position - 1] if position > 0 else None
    following = pages[position + 1] if 0 <= position < len(pages) - 1 else None

    return view(
        request,
        "guide/page.html",
        {
            "doc": doc,
            "slug": slug,
            "groups": navigation(pages),
            "previous": previous,
            "next": following,
            "github_url": GITHUB_URL,
        },
    )
