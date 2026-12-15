---
title: Aturan arsitektur
group: Lanjutan
order: 16
description: Aturan yang menjaga proyek tetap rapi.
---

Proyek ini disusun agar `app/core/` suatu saat bisa dipisah menjadi package sendiri.
Karena itu:

1. **`core/` tidak boleh meng-import apa pun dari `modules/`.**
2. Hal yang bisa berbeda antarproyek diatur lewat `Settings`, bukan ditulis langsung di core.
3. Router tidak berisi logika bisnis atau query; router memanggil service.
4. Service mengatur transaksi (`commit`); repository hanya query (`flush`).
5. Nama modul, class, dan fungsi berbahasa Inggris; pesan untuk pengguna berbahasa Indonesia.
