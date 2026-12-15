---
title: Autentikasi
group: Dasar
order: 7
description: Login, token, role, dan proteksi endpoint.
---

Alur untuk client/frontend:

1. `POST /api/auth/login` dengan `{"email", "password"}` → `access_token` (30 menit)
   dan `refresh_token` (30 hari).
2. Kirim header `Authorization: Bearer <access_token>` di setiap request.
3. Saat mendapat 401 karena token kedaluwarsa, panggil `POST /api/auth/refresh` dengan
   `{"refresh_token"}` → pasangan token **baru**. Refresh token lama langsung tidak berlaku.
4. Logout: `POST /api/auth/logout` dengan `{"refresh_token"}`.

Mencoba di `/docs`: login, salin `access_token`, klik **Authorize**, tempel token-nya.

Melindungi endpoint. Di FastAPI, peran "route middleware" Laravel (`auth:sanctum`) dijalankan
oleh **dependency**, bukan middleware. Dependency bisa memberikan objek `user` ke endpoint dan
otomatis tampil (ikon gembok) di `/docs`:

```python
from app.modules.auth.dependencies import (
    AdminUser,
    CurrentUser,
    require_admin,
    require_login,
    require_role,
)

router = APIRouter(dependencies=[Depends(require_login)])  # seluruh router wajib login
router = APIRouter(dependencies=[Depends(require_admin)])  # seluruh router khusus admin


@router.get("/orders")
async def my_orders(user: CurrentUser): ...  # wajib login


@router.delete("/{id}")
async def destroy(id: int, admin: AdminUser): ...  # wajib admin
```

Catatan keamanan:

- Password disimpan dengan hash Argon2; refresh token disimpan sebagai hash SHA-256.
- Login gagal selalu menjawab "Email atau password salah" dengan waktu respons yang sama,
  sehingga tidak bisa dipakai untuk menebak email terdaftar.
- Jika refresh token yang sudah dipakai dipakai lagi (tanda dicuri), semua sesi user itu dicabut.
- Registrasi publik selalu menghasilkan role `user`. Admin dibuat lewat `user:create --admin`
  atau oleh admin lain di `/api/users`.
- Mengganti `SECRET_KEY` membuat semua access token tidak berlaku.
