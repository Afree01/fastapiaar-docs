---
title: Struktur proyek
group: Memulai
order: 3
description: Letak file dan isi setiap modul.
---

```
├── manage.py               # pintu masuk CLI
├── migrations/             # file migration database (Alembic)
├── app/
│   ├── main.py             # create_app(): merakit aplikasi
│   ├── core/               # ← framework: jangan taruh logika aplikasi di sini
│   │   ├── config.py       # Settings dari .env
│   │   ├── database.py     # engine, Base, DBSession
│   │   ├── repository.py   # BaseRepository (CRUD generik)
│   │   ├── service.py      # BaseService (CRUD generik + commit)
│   │   ├── pagination.py   # Page, PageParamsDep
│   │   ├── exceptions.py   # NotFoundError, ConflictError, ... + handler
│   │   ├── validation.py   # terjemahan pesan validasi
│   │   ├── security.py     # hash password, JWT, BearerToken
│   │   ├── rate_limit.py   # rate_limit("5/minute")
│   │   ├── views.py        # view(request, "halaman.html"), halaman error
│   │   ├── mail.py         # mail.send(Message(...))
│   │   ├── queue.py        # @task, dispatch, worker
│   │   ├── cache.py        # cache.get/set/remember
│   │   ├── factory.py      # Factory untuk data contoh
│   │   ├── testing.py      # plugin pytest: fixture, acting_as
│   │   ├── cli.py          # perintah manage.py
│   │   └── templates/      # template untuk make:module dan halaman error bawaan
│   ├── templates/
│   │   ├── views/          # layout dan halaman HTML (Jinja2)
│   │   └── mail/           # template email (Jinja2)
│   ├── static/             # CSS, JS, gambar → /static/...
│   └── modules/            # ← aplikasi: satu folder per fitur
│       ├── auth/           # login, register, refresh, logout, me
│       ├── user/           # model User, manajemen user (admin), email selamat datang
│       ├── home/           # halaman beranda / (contoh view)
│       └── health/         # GET /api/health
└── tests/
```

Setiap modul berisi file-file berikut, semuanya opsional:

| File | Isi |
|---|---|
| `router.py` | endpoint API (di bawah `/api`); hanya menerima request dan memanggil service |
| `web.py` | halaman HTML (tanpa prefix `/api`, tidak tampil di `/docs`) |
| `templates/` | template halaman milik modul, dipanggil sebagai `<modul>/<file>.html` |
| `schemas.py` | schema Pydantic untuk input dan output |
| `models.py` | model tabel (SQLAlchemy) |
| `service.py` | logika bisnis dan transaksi (commit) |
| `repository.py` | query database |
| `tasks.py` | task untuk queue |
| `factories.py` | factory data contoh untuk test |
| `commands.py` | perintah CLI tambahan untuk modul ini |

Router, halaman web, model, task, dan perintah CLI di setiap modul **terdaftar otomatis**; tidak perlu
mengedit `main.py`.
