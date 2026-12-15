---
title: Halaman web dan Markdown
group: Fitur
order: 10
description: Template HTML, file statis, dan konten Markdown.
---

Selain API JSON, modul bisa punya halaman HTML. Taruh route-nya di `web.py` (bukan
`router.py`) dan template-nya di folder `templates/` milik modul:

```
app/modules/docs/
├── web.py
└── templates/
    ├── index.html
    └── page.html
```

```python
# app/modules/docs/web.py
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.core.exceptions import NotFoundError
from app.core.views import view

router = APIRouter(prefix="/docs-site")
PAGES = {"instalasi": "Instalasi", "konfigurasi": "Konfigurasi"}


@router.get("", response_class=HTMLResponse)
async def index(request: Request):
    return view(request, "docs/index.html", {"pages": PAGES})


@router.get("/{slug}", response_class=HTMLResponse)
async def page(request: Request, slug: str):
    if slug not in PAGES:
        raise NotFoundError("Halaman dokumentasi tidak ditemukan")
    return view(request, "docs/page.html", {"title": PAGES[slug]})
```

```jinja
{# app/modules/docs/templates/page.html #}
{% extends "layouts/app.html" %}

{% block title %}{{ title }} · {{ app_name }}{% endblock %}

{% block content %}
<h1>{{ title }}</h1>
{% endblock %}
```

- Route di `web.py` **tidak** memakai prefix `/api` dan tidak tampil di dokumentasi API
  (`/docs`). Hati-hati memakai prefix `/docs`, karena URL itu sudah dipakai FastAPI.
- Template dicari di `app/templates/views/` dulu, lalu di `templates/` milik modul
  (`docs/page.html` → `app/modules/docs/templates/page.html`). Jadi template modul bisa
  ditimpa tanpa mengubah modulnya.
- Layout dasar ada di `app/templates/views/layouts/app.html`, dengan block `title`, `head`,
  `nav`, `content`, `footer`, dan `scripts`.
- Di setiap template tersedia `app_name`, `app_env`, `request`, `url_for()`, dan
  `static("css/app.css")`. `static()` menambahkan `?v=...` sehingga browser otomatis memuat
  versi terbaru setelah file berubah.
- File di `app/static/` bisa diakses di `/static/...`.
- Isi `{{ ... }}` di-escape otomatis (aman dari XSS). Variabel yang lupa dikirim langsung
  menimbulkan error; untuk variabel opsional pakai `{% if x is defined %}`.
- **Halaman error:** browser yang membuka halaman web yang tidak ada (atau memicu
  `NotFoundError` dan sejenisnya) mendapat halaman HTML, bukan JSON. Buat
  `app/templates/views/errors/404.html` (atau `errors/default.html` untuk semua kode) untuk
  mengganti tampilannya; variabel yang tersedia: `status_code`, `title`, `message`. Request
  ke `/api/...` tetap mendapat JSON.
- **Belum tersedia:** login berbasis cookie/session dan proteksi CSRF untuk form. Halaman web
  saat ini cocok untuk konten publik (dokumentasi, landing page, blog). Form yang mengubah
  data sebaiknya tetap lewat API.

Modul `home` (halaman `/`) adalah contoh; hapus atau ubah sesuai kebutuhan.

## Markdown

Untuk teks di template: `{{ artikel.isi | markdown }}`.

Untuk situs dokumentasi atau blog, tulis kontennya sebagai file `.md`:

```
content/docs/
├── instalasi.md        → /panduan/instalasi
├── konfigurasi.md      → /panduan/konfigurasi
└── fitur/
    ├── index.md        → /panduan/fitur
    └── queue.md        → /panduan/fitur/queue
```

```markdown
---
title: Instalasi
order: 1
---

## Kebutuhan

Python 3.12 atau lebih baru.
```

```python
# app/modules/guide/web.py
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.core.markdown import list_markdown_pages, load_markdown_page
from app.core.views import view

router = APIRouter(prefix="/panduan")
CONTENT = "content/docs"


@router.get("/{slug:path}", response_class=HTMLResponse)
async def page(request: Request, slug: str):
    doc = load_markdown_page(CONTENT, slug)  # halaman tidak ada → 404 HTML
    pages = list_markdown_pages(CONTENT)  # untuk menu samping
    return view(request, "guide/page.html", {"doc": doc, "pages": pages})
```

```jinja
{# app/modules/guide/templates/page.html #}
{% extends "layouts/app.html" %}

{% block title %}{{ doc.title }} · {{ app_name }}{% endblock %}

{% block content %}
<nav>
  {% for p in pages %}<a href="/panduan/{{ p.slug }}">{{ p.title }}</a> {% endfor %}
</nav>
<article class="prose">
  <h1>{{ doc.title }}</h1>
  <ul>{% for h in doc.toc %}<li><a href="#{{ h.id }}">{{ h.text }}</a></li>{% endfor %}</ul>
  {{ doc.html }}
</article>
{% endblock %}
```

- `doc.title` diambil dari `title` di front matter, atau dari judul `#` pertama. `doc.meta`
  berisi semua isi front matter. `doc.toc` berisi judul `##` dan `###` beserta `id`-nya,
  untuk daftar isi.
- `list_markdown_pages()` mengurutkan halaman menurut `order`, lalu nama file. File yang
  diawali `_` (misalnya `_draft.md`) tidak ditampilkan.
- Didukung: CommonMark, tabel, `~~coret~~`, dan blok kode (` ```python `) dengan class
  `language-python`, sehingga bisa diwarnai dengan highlight.js atau Prism.
- `load_markdown_page()` menolak slug seperti `../../.env`, jadi URL tidak bisa membaca file
  di luar folder konten. Hasil render di-cache dan otomatis diperbarui saat file `.md` diubah.
- HTML mentah di dalam Markdown di-escape. Untuk konten yang kamu tulis sendiri dan butuh
  HTML, pakai `load_markdown_page(..., html=True)`; **jangan** untuk input pengguna.
- Class `prose` di `app.css` sudah mengatur tampilan judul, tabel, kode, dan kutipan.
