Perubahan otentikasi dan UI (Admin-only)

Ringkasan:
- Menghapus pendaftaran publik (register) — pendaftaran pengguna dinonaktifkan.
- Login dibatasi hanya untuk akun admin (field `is_admin` pada `users` harus true).
- Tampilan `login` disederhanakan menjadi form minimal untuk admin.
- Dashboard utama disederhanakan menjadi tampilan admin minimal dengan link cepat.
- Menghapus `RegisteredUserController` dan view `auth/register.blade.php`.
- Menambahkan halaman error 403 yang menjelaskan tindakan (logout + link login).

File yang diubah / dihapus:
- routes/auth.php — register routes dihapus, login tetap ada.
- app/Http/Requests/Auth/LoginRequest.php — verifikasi tambahan: hanya admin boleh login.
- app/Http/Controllers/Auth/RegisteredUserController.php — DIHAPUS
- resources/views/auth/register.blade.php — DIHAPUS
- resources/views/auth/login.blade.php — disederhanakan
- resources/views/dashboard.blade.php — layout dashboard dibuat minimal
- resources/views/welcome.blade.php — link register dihapus
- resources/views/errors/403.blade.php — ditambahkan untuk panduan logout

Langkah penggunaan setelah perubahan:
1. Pastikan ada user admin di database (seed atau ubah manual):

   php artisan db:seed --class=UserSeeder

   atau via tinker:

   php artisan tinker
   >>> $u = App\\Models\\User::where('email', 'admin@kayura-furniture.test')->first();
   >>> $u->is_admin = true; $u->save();

2. Akses panel admin:
   - Buka `http://localhost/login` — form untuk admin.
   - Login dengan akun admin (contoh default: admin@kayura-furniture.test / password).
   - Setelah login, buka `/dashboard` atau `/admin` untuk manajemen.

3. Jika terjebak dengan akun non-admin dan melihat `403`:
   - Gunakan tombol `Logout` pada halaman 403 atau header.
   - Login kembali menggunakan akun admin.

Cara mengembalikan (revert) pendaftaran publik kalau perlu:
- Tambahkan kembali route dan file `RegisteredUserController` atau restore dari VCS.

Catatan teknis dan alasan:
- Karena web hanya sebagai media pemasaran dan order via WhatsApp, pendaftaran pengguna tidak diperlukan.
- Pembatasan login di level `LoginRequest` memastikan user biasa tidak dapat login ke UI admin.
- `EnsureAdmin` middleware tetap melindungi route admin secara eksplisit.

Jika kamu mau, saya bisa:
- Menambahkan halaman manajemen user (admin-only) untuk mengatur admin dari UI.
- Menghapus lebih banyak file/komponen auth yang tidak terpakai (mis. verify-email, password reset) sesuai kebutuhan.
