# Kayura Furniture

Aplikasi e-commerce furnitur berbasis Laravel 13 dan Livewire 4.3 untuk manajemen order, pelacakan produksi, pembayaran, pengiriman, dan verifikasi ulasan.

## Fitur Utama

- Halaman katalog produk dengan detail produk.
- Form pemesanan dan tracking order publik.
- Admin dashboard untuk manajemen order, pembayaran, progress produksi, dan pengiriman.
- Sistem review produk dengan persetujuan dan label verifikasi pembelian.
- Otomatisasi perhitungan deposit dan sisa pembayaran.

## Persyaratan

- PHP ^8.3
- Composer
- Node.js 18+ dan npm
- Database MySQL / PostgreSQL / SQLite
- Web server Apache atau Nginx

## Setup Lokal

1. Install dependensi PHP:

```bash
composer install
```

2. Copy environment file:

```bash
cp .env.example .env
```

3. Generate app key:

```bash
php artisan key:generate
```

4. Buat database dan atur koneksi pada `.env`.

5. Jalankan migrasi:

```bash
php artisan migrate
```

6. Link storage publik:

```bash
php artisan storage:link
```

7. Install dependensi frontend dan build aset:

```bash
npm install
npm run dev
```

8. Jalankan server lokal:

```bash
php artisan serve
```

## Menjalankan Test

Untuk menjalankan suite test:

```bash
php artisan test
```

## Deployment

Lihat dokumentasi deploy lengkap di [`DEPLOYMENT.md`](DEPLOYMENT.md).

## Struktur Proyek

- `app/` - logika aplikasi, model, Livewire, controller
- `database/` - migrasi, seeders, factories
- `resources/views/` - Blade templates
- `public/` - entry point dan aset publik
- `routes/` - definisi route web

## Kontribusi

Jika ingin menambah fitur atau memperbaiki bug, silakan fork repository dan buat pull request.

## Lisensi

Aplikasi ini menggunakan lisensi MIT.
