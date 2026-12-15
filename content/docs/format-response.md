---
title: Format response
group: Dasar
order: 8
description: Bentuk JSON untuk data, daftar, dan error.
---

Mengikuti gaya bawaan FastAPI:

```jsonc
// Data tunggal: dikembalikan apa adanya
{"id": 1, "name": "Kopi", "created_at": "2026-12-15T06:40:13Z", ...}

// Daftar dengan pagination
{"data": [...], "meta": {"page": 1, "per_page": 15, "total": 42, "last_page": 3}}

// Error
{"detail": "Product tidak ditemukan"}

// Error validasi (422): struktur bawaan FastAPI, pesan berbahasa Indonesia
{"detail": [{"type": "missing", "loc": ["body", "name"], "msg": "Wajib diisi", ...}]}
```

Waktu selalu dalam UTC (akhiran `Z`); konversi ke zona waktu lokal dilakukan di client.

Lempar exception dari service/repository, bukan `HTTPException`:

| Exception | Status | Pesan default |
|---|---|---|
| `BadRequestError` | 400 | Permintaan tidak valid |
| `UnauthorizedError` | 401 | Silakan login terlebih dahulu |
| `ForbiddenError` | 403 | Anda tidak memiliki akses |
| `NotFoundError` | 404 | Data tidak ditemukan |
| `ConflictError` | 409 | Data bertentangan dengan data yang sudah ada |
| `TooManyRequestsError` | 429 | Terlalu banyak percobaan, coba lagi nanti |

Pelanggaran UNIQUE/FOREIGN KEY otomatis menjadi 409. Error tak terduga menjadi 500
"Terjadi kesalahan pada server" (detail hanya tampil saat `APP_DEBUG=true`).

Pesan validasi bisa diubah dari proyek:

```python
from app.core.validation import MESSAGES

MESSAGES["missing"] = "Field ini harus diisi"
```
