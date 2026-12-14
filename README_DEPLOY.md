# GIXSS GLORY — Vercel + Pterodactyl

Paket ini memisahkan tampilan dan mesin backend:
- **Vercel**: halaman login, dashboard, admin panel, console, assets, dan API proxy.
- **Pterodactyl**: aplikasi Python asli (`app.py`) yang menjalankan proses backend persisten.

## 1. Jalankan backend di Pterodactyl
1. Buat server dengan Python 3.11.
2. Upload ZIP ini ke server Pterodactyl, lalu extract seluruh isinya.
3. Pastikan allocation/port tersedia.
4. Startup command: `bash start.sh`.
5. Tunggu log `GIXSS BR Rank Glory Web Server Online`.
6. Catat alamat backend publik beserta port allocation. Contoh format: `http://HOST:PORT` atau `https://api.domain-anda.tld`.

## 2. Deploy frontend ke Vercel
1. Tanpa GitHub: install Vercel CLI (`npm i -g vercel`), masuk ke folder hasil extract ZIP yang berisi `vercel.json`, lalu jalankan `vercel` untuk link/deploy project. Untuk production jalankan `vercel --prod`.
2. Di Vercel → Project → Settings → Environment Variables, tambahkan:
   - Name: `BACKEND_URL`
   - Value: alamat backend Pterodactyl, tanpa garis miring di akhir. Contoh `http://HOST:PORT`.
   - Environment: Production (tambahkan Preview jika diperlukan).
3. Redeploy project setelah menambahkan variable.
4. Buka domain Vercel. Login, dashboard, admin, dan console menggunakan API dari backend Pterodactyl melalui proxy same-origin.

## 3. Pengaturan wajib
- Ubah `ADMIN_PASSWORD` di `config.py` sebelum server backend dipublikasikan, lalu restart Pterodactyl.
- Jangan memasukkan token/password akun game ke URL Vercel atau file frontend.
- Backend Pterodactyl harus bisa diakses dari internet melalui alamat publik. `localhost` / `127.0.0.1` tidak bisa dipakai sebagai `BACKEND_URL`.
- Jika provider Pterodactyl hanya menyediakan HTTP, gunakan alamat `http://HOST:PORT`. Untuk produksi, HTTPS pada domain backend lebih disarankan.
- Penyimpanan JSON tetap berada di filesystem Pterodactyl. Simpan backup folder data (`accounts.json`, `users.json`, `teams/`, dan file JSON lain) secara berkala; jangan menghapus volume/server backend.

## URL yang tersedia
- `/` atau `/login` — login
- `/dashboard` — dashboard pengguna
- `/admin-panel` — admin panel
- `/index` — console
- `/api/*` — diteruskan ke backend Pterodactyl

## Catatan kompatibilitas
Vercel tidak menjalankan proses Python/TCP/UDP persisten dari aplikasi ini. Karena itu mesin backend tetap hidup di Pterodactyl. Vercel hanya menyajikan UI dan meneruskan request HTTP API. Fitur real-time/operasi yang membutuhkan backend aktif akan bergantung pada status server Pterodactyl.
