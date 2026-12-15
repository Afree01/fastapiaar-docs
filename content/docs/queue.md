---
title: Queue
group: Fitur
order: 12
description: Menjalankan pekerjaan lambat di belakang.
---

Untuk pekerjaan lambat (kirim email, olah file, panggil API lain) agar response tetap cepat.
Definisikan task di `app/modules/<modul>/tasks.py`:

```python
from app.core.queue import task


@task(max_attempts=3, backoff=60, timeout=60)
async def send_invoice(order_id: int) -> None: ...
```

Menjalankan:

```python
await send_invoice.dispatch(order.id)  # masuk antrean
await send_invoice.later(300).dispatch(order.id)  # ditunda 5 menit
await send_invoice.on_queue("emails").dispatch(order.id)  # antrean tertentu
await send_invoice.using(db).dispatch(order.id)  # ikut transaksi session db
await send_invoice(order.id)  # langsung, tanpa antrean
```

- Argumen harus bisa diubah ke JSON: kirim `order.id`, **bukan** objek `Order`. Task membaca
  ulang datanya dari database (`async with SessionLocal() as db: ...`).
- Dispatch **setelah** commit, atau pakai `.using(db)` agar job ikut tersimpan saat commit.
  Kalau tidak, worker bisa menjalankan job sebelum datanya ada.
- `QUEUE_DRIVER=sync` (default) menjalankan task langsung saat dispatch, sehingga tidak butuh
  worker. `.later()` diabaikan dan error task langsung terlihat di request.
- `QUEUE_DRIVER=database` menyimpan job di tabel `jobs`. Jalankan worker:
  ```powershell
  python manage.py queue:work                       # antrean "default"
  python manage.py queue:work --queue emails,default  # urutan = prioritas
  ```
  Beberapa worker boleh berjalan bersamaan. Job yang gagal diulang setelah `backoff` detik;
  setelah `max_attempts` kali dipindah ke `failed_jobs` (lihat `queue:failed`, `queue:retry`).
  Jika worker mati di tengah job, job itu diambil ulang setelah `QUEUE_RETRY_AFTER` detik,
  jadi buat task yang aman dijalankan lebih dari sekali.

Contoh nyata: `send_welcome_email` di `app/modules/user/tasks.py`, di-dispatch saat register.
