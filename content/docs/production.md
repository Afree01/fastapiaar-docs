---
title: Menjalankan di production
group: Lanjutan
order: 15
description: Checklist sebelum aplikasi dipakai sungguhan.
---

- Set `APP_ENV=production` dan **`APP_DEBUG=false`**.
- Isi `SECRET_KEY` yang berbeda dari lingkungan development.
- Isi `CORS_ORIGINS` hanya dengan domain frontend yang sah.
- Jalankan migration sebelum aplikasi baru dinyalakan: `python manage.py migrate`.
- Jalankan server tanpa reload:
  ```bash
  uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips="*"
  ```
  `--proxy-headers` diperlukan jika di belakang reverse proxy (Nginx, Caddy, load balancer)
  agar rate limiting membaca IP asli client. Sesuaikan `--forwarded-allow-ips` dengan IP proxy.
- Mail: `MAIL_DRIVER=smtp` beserta kredensialnya, lalu cek dengan `mail:test`.
- Queue: `QUEUE_DRIVER=database`, lalu jalankan `python manage.py queue:work` sebagai
  layanan yang selalu hidup dan dinyalakan ulang otomatis bila mati (systemd, Supervisor,
  NSSM di Windows, atau Docker `restart: always`). Restart worker setiap deploy agar memakai
  kode terbaru.
- Cache: dengan beberapa worker server, pertimbangkan `CACHE_DRIVER=database`.
- Jadwalkan harian (cron/Task Scheduler): `auth:prune-tokens` dan, jika memakai cache
  database, `cache:prune`.
