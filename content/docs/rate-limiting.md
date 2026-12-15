---
title: Rate limiting
group: Dasar
order: 9
description: Membatasi jumlah request.
---

Login dan register dibatasi `AUTH_RATE_LIMIT` per IP. Untuk endpoint lain:

```python
from app.core.rate_limit import rate_limit

@router.post("/contact", dependencies=[Depends(rate_limit("3/hour"))])
```

Jika batas terlampaui: status 429 dengan header `Retry-After` (detik).

**Batasan:** hitungan disimpan di memori proses. Dengan beberapa worker
(`--workers 4`), setiap worker menghitung sendiri-sendiri, dan hitungan hilang saat server
restart. Untuk skala besar, ganti dengan penyimpanan bersama seperti Redis.
