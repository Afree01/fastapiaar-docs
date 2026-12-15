---
title: Cache
group: Fitur
order: 13
description: Menyimpan hasil sementara.
---

```python
from app.core.cache import cache

await cache.set("kurs:usd", 16_250, ttl=600)  # 10 menit; ttl=None = selamanya
await cache.get("kurs:usd")  # None jika tidak ada
await cache.delete("kurs:usd")

# Ambil dari cache; jika belum ada, hitung, simpan, lalu kembalikan
stats = await cache.remember("dashboard:stats", 300, hitung_statistik)
```

- Nilai harus bisa diubah ke JSON. Untuk schema Pydantic simpan
  `model.model_dump(mode="json")`; objek ORM jangan disimpan langsung.
- `remember` yang dipanggil bersamaan untuk key yang sama hanya menghitung sekali. Error tidak
  ikut disimpan.
- `memory` (default) paling cepat, tapi hilang saat restart dan setiap worker server punya cache
  sendiri. `database` dipakai bersama semua worker; jadwalkan `cache:prune`.
- Hapus cache saat datanya berubah (mis. di service setelah update), atau pakai `ttl` pendek.
