---
title: Konfigurasi
group: Dasar
order: 6
description: Semua pengaturan di file .env.
---

| Variabel | Default | Keterangan |
|---|---|---|
| `APP_NAME` | `FastAPI AAR` | judul di dokumentasi API |
| `APP_ENV` | `local` | `local`, `testing`, `production`, ... |
| `APP_DEBUG` | `true` | **wajib `false` di production**: menyembunyikan detail error |
| `API_PREFIX` | `/api` | awalan semua endpoint modul |
| `SECRET_KEY` | *(kosong)* | **wajib**, min. 32 karakter; buat dengan `key:generate` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30` | masa berlaku access token |
| `REFRESH_TOKEN_EXPIRE_DAYS` | `30` | masa berlaku sesi login |
| `RATE_LIMIT_ENABLED` | `true` | aktif/nonaktifkan rate limiting |
| `AUTH_RATE_LIMIT` | `5/minute` | batas login dan register per IP |
| `CORS_ORIGINS` | *(kosong)* | origin frontend, pisahkan dengan koma |
| `CORS_ALLOW_CREDENTIALS` | `false` | hanya perlu `true` jika memakai cookie |
| `PAGINATION_PER_PAGE` | `15` | jumlah data per halaman default |
| `PAGINATION_MAX_PER_PAGE` | `100` | batas maksimum `per_page` |
| `DATABASE_URL` | SQLite `./database.db` | lihat contoh di `.env.example` |
| `DB_ECHO` | `false` | tampilkan query SQL di log |
| `MODULE_AUTH_DEPENDENCY` | `app.modules.auth.dependencies:require_login` | proteksi yang dipasang `make:module`; kosongkan agar modul baru publik |
| `VIEWS_DIR` | `app/templates/views` | folder layout dan halaman HTML |
| `STATIC_DIR` / `STATIC_URL` | `app/static` / `/static` | folder file statis dan URL-nya |
| `MAIL_DRIVER` | `log` | `log` (tampil di console) atau `smtp` |
| `MAIL_HOST` / `MAIL_PORT` | `localhost` / `587` | server SMTP |
| `MAIL_USERNAME` / `MAIL_PASSWORD` | *(kosong)* | login SMTP |
| `MAIL_ENCRYPTION` | `starttls` | `starttls` (port 587), `ssl` (port 465), atau `none` |
| `MAIL_FROM_ADDRESS` / `MAIL_FROM_NAME` | `noreply@example.com` / `APP_NAME` | pengirim |
| `MAIL_TEMPLATES_DIR` | `app/templates/mail` | folder template email |
| `QUEUE_DRIVER` | `sync` | `sync` (langsung jalan) atau `database` (butuh worker) |
| `QUEUE_RETRY_AFTER` | `90` | detik sebelum job yang macet diambil ulang |
| `CACHE_DRIVER` | `memory` | `memory` atau `database` |
| `CACHE_TTL` | `3600` | masa simpan default (detik) |
| `CACHE_PREFIX` | *(kosong)* | awalan key, berguna jika beberapa aplikasi berbagi database |

Untuk PostgreSQL atau MySQL, pasang driver async-nya (`pip install asyncpg` atau
`pip install aiomysql`) lalu ganti `DATABASE_URL`.
