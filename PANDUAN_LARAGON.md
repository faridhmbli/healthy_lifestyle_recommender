# Panduan Instalasi Healthy Lifestyle Recommender di Laragon

Aplikasi ini terdiri dari dua bagian: **Backend (Python Flask)** dan **Frontend (PHP)**. Berikut adalah langkah-langkah untuk menjalankannya di Laragon (Windows).

## 1. Persiapan Frontend (PHP)

1. Buka folder instalasi Laragon Anda (biasanya di `C:\laragon`).
2. Masuk ke folder `www`.
3. Buat folder baru bernama `healthy-lifestyle`.
4. Salin seluruh isi dari folder `frontend` aplikasi ini ke dalam folder `C:\laragon\www\healthy-lifestyle`.
5. Pastikan Laragon sedang berjalan dan klik **"Reload"** atau **"Start All"**.
6. Anda sekarang dapat mengakses frontend di `http://healthy-lifestyle.test` atau `http://localhost/healthy-lifestyle`.

## 2. Persiapan Backend (Python)

Backend berfungsi sebagai otak AI yang memberikan rekomendasi.

1. Pastikan Anda sudah menginstal **Python** di Windows Anda. Jika belum, Anda bisa mengunduhnya di [python.org](https://www.python.org/).
2. Buka folder `backend` aplikasi ini.
3. Klik dua kali pada file `run_backend.bat`. File ini akan secara otomatis:
   - Membuat Virtual Environment (`venv`).
   - Menginstal semua library yang dibutuhkan (Flask, Pandas, Scikit-Learn, dll).
   - Menjalankan server backend di `http://localhost:5000`.
4. **PENTING:** Biarkan jendela hitam (command prompt) tersebut tetap terbuka selama Anda menggunakan aplikasi.

## 3. Cara Menggunakan

1. Pastikan Backend sudah berjalan (Jendela `run_backend.bat` aktif).
2. Buka browser dan akses `http://localhost/healthy-lifestyle`.
3. Klik **"Mulai Sekarang"**.
4. Isi profil kesehatan Anda.
5. Klik **"Dapatkan Rekomendasi"**.
6. Sistem AI akan menganalisis data Anda dan memberikan saran Nutrisi, Aktivitas Fisik, dan Pola Tidur.

## Troubleshooting

- **Gagal Terhubung ke API:** Pastikan jendela backend (`run_backend.bat`) sudah menampilkan pesan "Running on http://0.0.0.0:5000".
- **Python tidak ditemukan:** Jika saat menjalankan `run_backend.bat` muncul pesan error bahwa python tidak ditemukan, pastikan Python sudah terinstal dan opsi "Add Python to PATH" sudah dicentang saat instalasi.
- **Port 5000 terpakai:** Jika ada aplikasi lain yang menggunakan port 5000, backend mungkin gagal berjalan. Pastikan tidak ada aplikasi lain (seperti Docker atau aplikasi Flask lain) yang sedang berjalan di port tersebut.

---
Dibuat untuk mempermudah penggunaan di lingkungan Laragon.
