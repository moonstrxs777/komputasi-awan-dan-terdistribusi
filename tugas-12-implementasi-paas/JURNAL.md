# Jurnal Proses — Tugas 12
## Implementasi Platform as a Service (PaaS)

### 1. Platform PaaS Dipilih

- **Nama platform:** PythonAnywhere.
- **Alasan pemilihan:** PythonAnywhere dipilih sebagai platform deployment aplikasi FoodGo karena menyediakan layanan hosting gratis melalui paket Beginner tanpa mengharuskan pengguna memasukkan informasi kartu kredit atau melakukan penambahan metode pembayaran. Hal ini menjadi pertimbangan utama kelompok dalam memilih platform PaaS agar proses deployment dapat dilakukan tanpa menimbulkan biaya tambahan.

  Selain itu, PythonAnywhere mendukung aplikasi berbasis Python dan framework Flask, sehingga sesuai dengan teknologi yang digunakan dalam pengembangan aplikasi FoodGo. Platform ini juga menyediakan pengelolaan lingkungan Python dan konfigurasi aplikasi melalui dashboard, sehingga kelompok tidak perlu melakukan pengelolaan server secara manual.

### 2. Kendala Saat Deploy

- **Kendala pada platform Render:**

  Pada tahap awal, kelompok mencoba menggunakan Render sebagai platform deployment. Namun, ketika proses konfigurasi layanan Web Service dilakukan, muncul permintaan untuk menambahkan informasi kartu kredit melalui fitur Add Card. Karena kelompok ingin menggunakan layanan yang sepenuhnya gratis tanpa memasukkan informasi kartu kredit, proses deployment melalui Render tidak dilanjutkan.

- **Kendala pada penggunaan PythonAnywhere:**

  Setelah beralih ke PythonAnywhere, kelompok menemukan bahwa alamat domain gratis yang diberikan platform mengikuti username akun yang digunakan untuk mendaftar. Oleh karena itu, untuk mendapatkan alamat domain yang lebih sesuai dengan identitas aplikasi FoodGo, kelompok membuat akun baru dengan username `foodgopaas`, sehingga memperoleh alamat domain `foodgopaas.pythonanywhere.com`.

  Selain itu, proses deployment memerlukan beberapa konfigurasi tambahan, seperti pembuatan virtual environment, instalasi library Flask dan Gunicorn, pengaturan Virtualenv, serta penyesuaian file konfigurasi WSGI agar aplikasi dapat dijalankan melalui layanan hosting PythonAnywhere.

- **Cara mengatasi kendala:**

  Kelompok memutuskan untuk menggunakan PythonAnywhere sebagai alternatif dari Render. Selanjutnya, kelompok membuat akun baru menggunakan username `foodgopaas`, mengunggah file `app.py` dan `requirements.txt`, membuat virtual environment menggunakan Python 3.13.1, serta memasang Flask versi 3.0.3 dan Gunicorn versi 22.0.0. Setelah konfigurasi WSGI dan Virtualenv diselesaikan, aplikasi berhasil dijalankan dan dapat diakses melalui browser.

### 3. Link Aplikasi Aktif

Aplikasi FoodGo berhasil di-deploy menggunakan PythonAnywhere dan dapat diakses secara publik melalui tautan berikut:

**URL aplikasi:** https://foodgopaas.pythonanywhere.com/

**Pengujian endpoint Health Check:** https://foodgopaas.pythonanywhere.com/health

Hasil pengujian menunjukkan bahwa halaman utama FoodGo dapat ditampilkan dengan baik. Selain itu, endpoint `/health` berhasil memberikan respons JSON dengan status `ok`, yang menunjukkan bahwa aplikasi berjalan dengan baik pada platform PaaS PythonAnywhere.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 26/12/2026 | ChatGPT | Saran pembagian tugas kelompok | Pembagian tanggung jawab anggota | Acuan pembagian tugas |
| 26/12/2026 | ChatGPT | Panduan pengujian aplikasi Flask | Tahapan pengujian lokal | Referensi testing aplikasi |
| 30/12/2026 | ChatGPT | Panduan deployment PythonAnywhere | Konfigurasi platform PaaS | Referensi proses deployment |
| 31/12/2026 | ChatGPT | Panduan analisis PaaS dan IaaS | Perbandingan tanggung jawab dan keterbatasan PaaS | Draf analisis berdasarkan studi kasus FoodGo |
| 31/12/2026 | ChatGPT | Evaluasi README | Saran kelengkapan laporan | Acuan finalisasi laporan |
