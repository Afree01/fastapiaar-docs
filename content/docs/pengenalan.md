---
title: Pengenalan
group: Memulai
order: 1
description: Apa itu FastAPI AAR dan apa saja isinya.
---

Kerangka proyek ringan bergaya Laravel/Django di atas [FastAPI](https://fastapi.tiangolo.com).
FastAPI tetap dipakai apa adanya; yang ditambahkan adalah struktur, konvensi, CLI, dan
base class supaya fitur baru bisa dibuat cepat dan seragam.

**Fitur:** struktur modular per fitur · auto-discovery router, model, dan perintah CLI ·
CLI `manage.py` (generator modul, migration, server) · CRUD generik dengan pagination ·
error dan pesan validasi berbahasa Indonesia · autentikasi JWT dengan refresh token dan role ·
rate limiting · CORS · halaman web (template Jinja2 dan file statis) · mail · queue · cache ·
alat bantu test (fixture, factory, fake).

## Kebutuhan

- Python 3.12 atau lebih baru
- Database: SQLite (default, tanpa instalasi). PostgreSQL/MySQL juga bisa, lihat
  [Konfigurasi](/panduan/konfigurasi).

## Lisensi

[MIT](https://github.com/Afree01/fastapiaar/blob/main/LICENSE). Riwayat perubahan ada di [CHANGELOG.md](https://github.com/Afree01/fastapiaar/blob/main/CHANGELOG.md).
