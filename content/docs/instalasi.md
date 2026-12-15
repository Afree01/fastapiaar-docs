---
title: Instalasi
group: Memulai
order: 2
description: Memasang dan menjalankan proyek baru.
---

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"

copy .env.example .env                # Linux/macOS: cp .env.example .env
python manage.py key:generate         # isi SECRET_KEY di .env
python manage.py migrate              # buat tabel
python manage.py user:create --admin  # buat akun admin pertama
python manage.py serve
```

Buka dokumentasi API interaktif di <http://127.0.0.1:8000/docs>.
