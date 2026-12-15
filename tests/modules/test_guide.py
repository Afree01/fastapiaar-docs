import re

import pytest

from app.core.markdown import list_markdown_pages
from app.modules.guide.web import CONTENT_DIR

HTML = {"accept": "text/html"}
PAGES = list_markdown_pages(CONTENT_DIR)


def test_home_links_to_guide(client):
    response = client.get("/", headers=HTML)
    assert response.status_code == 200
    assert 'href="/panduan/instalasi"' in response.text


def test_guide_index_redirects_to_first_page(client):
    response = client.get("/panduan", follow_redirects=False)
    assert response.headers["location"] == f"/panduan/{PAGES[0].slug}"


@pytest.mark.parametrize("slug", [p.slug for p in PAGES])
def test_every_page_renders_with_valid_internal_links(client, slug):
    response = client.get(f"/panduan/{slug}", headers=HTML)

    assert response.status_code == 200
    assert response.text.count("<h1>") == 1
    for path, anchor in set(re.findall(r'href="(/panduan/[^"#]*)(#[^"]*)?"', response.text)):
        target = client.get(path, headers=HTML)
        assert target.status_code == 200, path
        if anchor:
            assert f'id="{anchor[1:]}"' in target.text, path + anchor


def test_prev_next_navigation(client):
    response = client.get(f"/panduan/{PAGES[1].slug}", headers=HTML)
    assert f'href="/panduan/{PAGES[0].slug}"><small>Sebelumnya' in response.text
    assert f'href="/panduan/{PAGES[2].slug}"><small>Berikutnya' in response.text


def test_missing_page_shows_html_404(client):
    response = client.get("/panduan/tidak-ada", headers=HTML)
    assert response.status_code == 404
    assert "Halaman panduan tidak ditemukan" in response.text
