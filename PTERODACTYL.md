# GIXSS GLORY — Backend Pterodactyl

Pterodactyl menjalankan mesin Python yang persisten. Frontend website disajikan oleh Vercel.

1. Buat server Python 3.11 dan upload/extract ZIP ini di root server.
2. Pastikan allocation tersedia. Aplikasi membaca `SERVER_PORT`, lalu `PORT`, lalu `WEB_PORT` di `config.py`.
3. Startup command: `bash start.sh`.
4. Tunggu log `GIXSS BR Rank Glory Web Server Online`.
5. Catat alamat publik allocation beserta port. Masukkan alamat itu ke Environment Variable Vercel `BACKEND_URL`, misalnya `http://HOST:PORT` (tanpa slash terakhir).
6. Akses website melalui domain Vercel, bukan alamat Pterodactyl.

Ubah `ADMIN_PASSWORD` di `config.py` sebelum dipublikasikan dan restart server. Jangan gunakan `localhost` atau `127.0.0.1` sebagai `BACKEND_URL`. Simpan backup file JSON dan folder `teams/` secara berkala.

Detail integrasi frontend dan deployment terdapat di `VERCEL_PTERODACTYL.md`.
