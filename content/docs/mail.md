---
title: Mail
group: Fitur
order: 11
description: Mengirim email dengan template.
---

```python
from app.core.mail import Message, mail

await mail.send(Message(to="budi@example.com", subject="Halo", text="Isi email"))

# Dengan template app/templates/mail/invoice.html dan/atau invoice.txt (Jinja2)
await mail.send(
    Message.from_template(
        "invoice", to=user.email, subject="Tagihan Anda", context={"total": 150_000}
    )
)
```

- Saat development (`MAIL_DRIVER=log`) email **tidak dikirim**, hanya ditampilkan di console.
- Isi variabel `{{ ... }}` di template `.html` di-escape otomatis. Variabel yang lupa dikirim
  langsung menimbulkan error, bukan email dengan bagian kosong. `{{ app_name }}` selalu tersedia.
- Cek konfigurasi SMTP: `python manage.py mail:test alamat@anda.com`.
- Mengirim email lambat (1 sampai 3 detik). Dari endpoint, kirim lewat [queue](/panduan/queue).
