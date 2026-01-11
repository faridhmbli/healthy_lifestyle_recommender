# Panduan Deployment Website Rekomendasi Gaya Hidup Sehat

Dokumen ini berisi instruksi untuk menjalankan website rekomendasi gaya hidup sehat yang telah dikembangkan berdasarkan proposal "PENGEMBANGAN AI AGENT BERBASIS WEB UNTUK REKOMENDASI GAYA HIDUP SEHAT".

## Struktur Proyek

Proyek ini terdiri dari dua komponen utama:

1. **Backend (Python + Flask)**: Menyediakan API untuk rekomendasi gaya hidup sehat menggunakan algoritma content-based filtering.
2. **Frontend (PHP + Bootstrap)**: Antarmuka pengguna yang responsif dan user-friendly.

## Persyaratan Sistem

### Backend
- Python 3.9 atau lebih tinggi
- Flask dan dependensi lainnya (lihat `backend/requirements.txt`)

### Frontend
- PHP 7.4 atau lebih tinggi
- Server web (Apache, Nginx, dll.)

## Cara Menjalankan Aplikasi

### Menjalankan Backend

1. Masuk ke direktori backend:
   ```
   cd healthy_lifestyle_recommender/backend
   ```

2. Buat dan aktifkan virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # Untuk Linux/Mac
   venv\Scripts\activate     # Untuk Windows
   ```

3. Install dependensi:
   ```
   pip install -r requirements.txt
   ```

4. Jalankan aplikasi Flask:
   ```
   flask run --host=0.0.0.0
   ```

   Backend akan berjalan di `http://localhost:5000`

### Menjalankan Frontend

1. Pastikan server web (Apache/Nginx) sudah terinstall dan berjalan.

2. Salin seluruh isi direktori frontend ke direktori web server Anda:
   - Untuk Apache: `/var/www/html/` (Linux) atau `htdocs/` (XAMPP di Windows)
   - Untuk Nginx: `/usr/share/nginx/html/`

3. Sesuaikan konfigurasi API endpoint di `config.php` jika diperlukan:
   ```php
   $api_base_url = 'http://localhost:5000';
   ```

4. Akses aplikasi melalui browser di `http://localhost` atau sesuai konfigurasi server web Anda.

## Deployment dengan Docker (Opsional)

Jika Anda memiliki Docker dan Docker Compose terinstall, Anda dapat menjalankan aplikasi dengan mudah menggunakan perintah berikut:

1. Masuk ke direktori utama proyek:
   ```
   cd healthy_lifestyle_recommender
   ```

2. Build dan jalankan container:
   ```
   docker-compose up -d
   ```

3. Akses aplikasi melalui browser di `http://localhost`

## Fitur Utama

1. **Profil Pengguna**: Pengguna dapat mengisi profil mereka termasuk usia, jenis kelamin, tinggi, berat badan, tingkat aktivitas, tujuan kesehatan, preferensi diet, kondisi kesehatan, dan alergi.

2. **Rekomendasi Nutrisi**: Sistem memberikan rekomendasi makanan berdasarkan profil pengguna.

3. **Rekomendasi Aktivitas Fisik**: Sistem memberikan rekomendasi aktivitas fisik yang sesuai dengan tingkat kebugaran dan tujuan kesehatan pengguna.

4. **Tips Pola Tidur**: Sistem memberikan tips untuk meningkatkan kualitas tidur.

## Algoritma Content-Based Filtering

Sistem ini menggunakan algoritma content-based filtering untuk memberikan rekomendasi yang dipersonalisasi berdasarkan:

1. Profil pengguna (usia, jenis kelamin, tinggi, berat badan, dll.)
2. Preferensi diet dan alergi
3. Tujuan kesehatan (penurunan berat badan, penambahan massa otot, kesehatan umum)
4. Tingkat aktivitas

Algoritma ini memfilter dan mengurutkan item berdasarkan kecocokan dengan profil pengguna, memastikan rekomendasi yang relevan dan personal.

## Troubleshooting

### Backend tidak dapat diakses
- Pastikan Flask berjalan di host `0.0.0.0` dan port `5000`
- Periksa apakah ada firewall yang memblokir port 5000

### Frontend tidak dapat terhubung ke backend
- Periksa nilai `$api_base_url` di `config.php`
- Pastikan tidak ada masalah CORS (Cross-Origin Resource Sharing)

### Rekomendasi tidak muncul
- Periksa apakah profil pengguna telah diisi dengan lengkap
- Periksa log backend untuk melihat apakah ada error

## Pengembangan Lebih Lanjut

Beberapa ide untuk pengembangan lebih lanjut:

1. Menambahkan fitur login dan register untuk menyimpan profil pengguna
2. Mengintegrasikan dengan perangkat wearable untuk data aktivitas real-time
3. Menambahkan fitur tracking progres
4. Meningkatkan algoritma rekomendasi dengan machine learning yang lebih canggih
