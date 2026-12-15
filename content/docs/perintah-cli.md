---
title: Perintah CLI
group: Memulai
order: 4
description: Semua perintah python manage.py.
---

Jalankan dengan `python manage.py <perintah>`. Tambahkan `--help` untuk detail.

| Perintah | Fungsi |
|---|---|
| `serve [--port 8000] [--reload/--no-reload]` | jalankan server (auto-reload mengikuti `APP_DEBUG`) |
| `make:module <nama> [--plural <jamak>] [--public]` | buat modul baru dengan CRUD lengkap (default wajib login) |
| `make:migration "<deskripsi>" [--empty]` | buat migration dari perubahan model |
| `migrate` | jalankan migration yang belum dijalankan |
| `migrate:rollback [--step N]` | batalkan migration terakhir |
| `migrate:status` | status setiap migration |
| `key:generate [--force] [--show]` | buat `SECRET_KEY` di `.env` |
| `user:create [--admin]` | buat user (password diminta tanpa ditampilkan) |
| `auth:prune-tokens` | hapus refresh token kedaluwarsa/dicabut (cocok dijadwalkan harian) |
| `mail:test <email>` | kirim email percobaan untuk mengecek konfigurasi mail |
| `queue:work [--queue a,b] [--stop-when-empty] [--max-jobs N]` | jalankan worker queue |
| `queue:failed` | daftar job yang gagal |
| `queue:retry <id\|all>` | masukkan kembali job gagal ke antrean |
| `queue:flush` | hapus semua catatan job gagal |
| `cache:clear` | kosongkan cache |
| `cache:prune` | hapus entri cache database yang kedaluwarsa |
