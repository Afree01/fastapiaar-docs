---
title: Testing
group: Lanjutan
order: 14
description: Fixture, factory, dan fake untuk test.
---

```powershell
pytest              # jalankan semua test
ruff check .        # cek kesalahan
ruff format .       # rapikan format
```

`tests/conftest.py` mengaktifkan plugin test dari framework:

```python
pytest_plugins = ["app.core.testing"]
```

Plugin ini memaksa lingkungan test yang aman: database in-memory, queue `sync`, cache
`memory`, dan **email selalu dipalsukan**. Test tidak pernah menyentuh `database.db` atau
server email sungguhan, meskipun `.env` berisi konfigurasi production.

| Fixture / helper | Fungsi |
|---|---|
| `client` | `TestClient` aplikasi dengan database sementara berisi semua tabel |
| `session_factory` | database sementara tersebut (dipakai juga oleh task dan factory) |
| `mail_fake` | `mail_fake.assert_sent(to=..., subject=...)`, `assert_nothing_sent()` |
| `queue_fake` | job dicatat, tidak dijalankan: `assert_dispatched(task)`, `run_all()` |
| `acting_as(client, user)` | kirim request sebagai user tanpa login |

Factory untuk membuat data contoh (letakkan di `app/modules/<modul>/factories.py`):

```python
class ProductFactory(Factory[Product]):
    model = Product

    def definition(self, n: int) -> dict:
        return {"name": f"Produk {n}", "price": 1000 * n}
```

Contoh test:

```python
from app.core.testing import acting_as
from app.modules.user.factories import UserFactory


def test_admin_can_list_users(client):
    acting_as(client, UserFactory().admin().create())
    UserFactory().create_many(3)

    response = client.get("/api/users")

    assert response.json()["meta"]["total"] == 4


def test_register_sends_welcome_email(client, mail_fake):
    client.post("/api/auth/register", json={...})
    mail_fake.assert_sent(to="budi@example.com", subject="Selamat datang")
```
