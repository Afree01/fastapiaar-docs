---
title: Membuat fitur baru
group: Dasar
order: 5
description: Dari make:module sampai endpoint jadi.
---

Contoh membuat fitur produk:

```powershell
python manage.py make:module product
```

Perintah ini membuat `app/modules/product/` dengan endpoint:

| Method | URL | Fungsi |
|---|---|---|
| GET | `/api/products?page=1&per_page=15` | daftar (paginated) |
| GET | `/api/products/{id}` | detail |
| POST | `/api/products` | tambah |
| PATCH | `/api/products/{id}` | ubah sebagian |
| DELETE | `/api/products/{id}` | hapus |

**Semua endpoint modul baru wajib login secara default** (aman secara default: lupa
membuka akses lebih mudah ketahuan daripada lupa menutupnya). Di `router.py` hasil generate:

```python
router = APIRouter(
    prefix="/products",
    tags=["Products"],
    dependencies=[Depends(require_login)],
)
```

- Khusus admin: ganti `require_login` dengan `require_admin`.
- Modul publik: buat dengan `make:module product --public`, atau hapus baris `dependencies`.
- Campuran (mis. daftar publik, tambah/ubah wajib login): buat dengan `--public`, lalu pasang
  `CurrentUser`/`AdminUser` di endpoint yang perlu dilindungi (lihat [Autentikasi](/panduan/autentikasi)).

Lalu:

1. Tambahkan kolom di `models.py`:
   ```python
   class Product(TimestampMixin, Base):
       __tablename__ = "products"

       id: Mapped[int] = mapped_column(primary_key=True)
       name: Mapped[str] = mapped_column(String(255))
       price: Mapped[int]
   ```
2. Tambahkan field di `schemas.py` (`ProductBase` untuk field bersama, `ProductUpdate` dengan
   semua field opsional):
   ```python
   class ProductBase(BaseModel):
       name: str = Field(min_length=1, max_length=255)
       price: int = Field(ge=0)


   class ProductUpdate(BaseModel):
       name: str | None = Field(default=None, min_length=1, max_length=255)
       price: int | None = Field(default=None, ge=0)
   ```
3. Buat dan jalankan migration:
   ```powershell
   python manage.py make:migration "create products table"
   python manage.py migrate
   ```

## Konvensi penamaan

Nama modul memakai **bahasa Inggris, bentuk tunggal**. Bentuk lain dibuat otomatis:

| Input | Modul | Class | Tabel | URL |
|---|---|---|---|---|
| `product` | `product` | `Product` | `products` | `/products` |
| `OrderItem` / `order-item` | `order_item` | `OrderItem` | `order_items` | `/order-items` |
| `category` | `category` | `Category` | `categories` | `/categories` |

Jika bentuk jamaknya keliru, tentukan sendiri: `make:module cactus --plural cacti`.

## Menambah logika bisnis

Override method di service, lalu panggil versi aslinya:

```python
class ProductService(BaseService[Product]):
    repository_class = ProductRepository

    async def create(self, data: ProductCreate) -> Product:
        if data.price > 1_000_000_000:
            raise BadRequestError("Harga terlalu besar")
        return await super().create(data)
```

Query khusus ditaruh di repository:

```python
class ProductRepository(BaseRepository[Product]):
    model = Product
    label = "Produk"  # dipakai di pesan "Produk tidak ditemukan"

    async def cheapest(self, limit: int = 5) -> list[Product]:
        stmt = select(Product).order_by(Product.price).limit(limit)
        return list(await self.db.scalars(stmt))
```

## Menambah perintah CLI dari modul

Buat `app/modules/<modul>/commands.py`:

```python
import typer


def register(cli: typer.Typer) -> None:
    @cli.command("product:import")
    def import_products(path: str):
        """Impor produk dari file CSV."""
        ...
```
