# Deployment Kayura Furniture

Dokumentasi ini menjelaskan cara men-deploy aplikasi Kayura Furniture pada lingkungan produksi.

## Persyaratan

- PHP ^8.3
- Composer
- Node.js 18+ dan npm
- MySQL / MariaDB / SQLite / PostgreSQL
- Web server: Nginx atau Apache
- Storage writable untuk `storage/` dan `bootstrap/cache`

## Installasi dan konfigurasi awal

1. Clone repository:

```bash
git clone <repo-url> kayura-furniture
cd kayura-furniture
```

2. Install dependensi PHP:

```bash
composer install --optimize-autoloader --no-dev
```

3. Copy file environment:

```bash
cp .env.example .env
```

4. Atur variabel environment di `.env`:

- `APP_NAME=Kayura Furniture`
- `APP_ENV=production`
- `APP_DEBUG=false`
- `APP_URL=https://example.com`
- `DB_CONNECTION=mysql`
- `DB_HOST=127.0.0.1`
- `DB_PORT=3306`
- `DB_DATABASE=nama_database`
- `DB_USERNAME=username`
- `DB_PASSWORD=password`
- `FILESYSTEM_DISK=public`

5. Generate application key:

```bash
php artisan key:generate
```

6. Buat direktori storage dan link simbolik:

```bash
php artisan storage:link
```

## Database dan migrasi

Jalankan migrasi dan seed data jika diperlukan:

```bash
php artisan migrate --force
php artisan db:seed
```

Gunakan `--force` di produksi agar migrasi berjalan tanpa prompt.

## Build aset frontend

Instal paket Node.js dan build aset:

```bash
npm install
npm run build
```

Aset hasil build akan tersimpan di `public/build`.

## Cache konfigurasi

Optimalkan aplikasi dengan caching:

```bash
php artisan config:cache
php artisan route:cache
php artisan view:cache
```

## Web server

Arahkan root web server ke folder `public/`.

### Contoh Nginx

```nginx
server {
    listen 80;
    server_name example.com;
    root /var/www/kayura-furniture/public;

    add_header X-Frame-Options "SAMEORIGIN";
    add_header X-Content-Type-Options "nosniff";
    add_header X-XSS-Protection "1; mode=block";

    index index.php;

    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }

    location ~ \.php$ {
        fastcgi_pass unix:/var/run/php/php8.3-fpm.sock;
        fastcgi_index index.php;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
        include fastcgi_params;
    }

    location ~ /\.ht {
        deny all;
    }
}
```

### Contoh Apache

Pastikan `DocumentRoot` menunjuk ke `public/`:

```apache
<VirtualHost *:80>
    ServerName example.com
    DocumentRoot "/var/www/kayura-furniture/public"

    <Directory "/var/www/kayura-furniture/public">
        AllowOverride All
        Require all granted
    </Directory>

    ErrorLog ${APACHE_LOG_DIR}/kayura-furniture-error.log
    CustomLog ${APACHE_LOG_DIR}/kayura-furniture-access.log combined
</VirtualHost>
```

## Queue dan background jobs

Jika menggunakan antrian, jalankan worker:

```bash
php artisan queue:work --tries=3
```

Untuk lingkungan produksi, gunakan supervisor atau systemd untuk memastikan worker berjalan terus.

## Maintenance dan rollback

- Masuk ke mode maintenance:

```bash
php artisan down
```

- Kembali online:

```bash
php artisan up
```

- Backup database dan file `storage/` sebelum deploy update.

## Tips tambahan

- Pastikan `APP_DEBUG=false` di produksi.
- Gunakan `LOG_LEVEL=error` untuk mengurangi noise log.
- Pastikan folder `storage/`, `bootstrap/cache/`, dan `public/storage/` dapat ditulis oleh web server.
- Jalankan `composer install --optimize-autoloader --no-dev` di server produksi.
