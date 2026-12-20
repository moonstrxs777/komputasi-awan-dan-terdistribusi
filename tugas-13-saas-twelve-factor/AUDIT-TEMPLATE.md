# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** [apakah ada masalah terkait satu codebase/version control di sini atau di alur kerja kelompok kalian sendiri?]

**Perbaikan:** [...]



## Factor II — Dependencies

**Temuan 1:** Dependency eksternal tidak dideklarasikan dalam file konfigurasi dependency
Pada file bad_app.py, terdapat penggunaan library eksternal requests melalui perintah import requests. Library tersebut digunakan untuk mengirim HTTP request ke layanan payment gateway. Namun, dependency requests tidak dicantumkan dalam file deklarasi dependency. Kondisi ini menyebabkan aplikasi bergantung pada ketersediaan package di lingkungan sistem tempat aplikasi dijalankan.

**Temuan 2:** Versi dependency tidak ditentukan secara eksplisit
Pada bad_app.py, tidak terdapat informasi mengenai versi library requests yang digunakan. Tidak adanya penguncian versi dapat menyebabkan aplikasi menggunakan versi package yang berbeda ketika dijalankan pada lingkungan pengembangan dan produksi. Perbedaan versi tersebut berpotensi menimbulkan ketidakkonsistenan perilaku aplikasi maupun masalah kompatibilitas dependency.

**Perbaikan 1:** 
Perbaikan dilakukan dengan membuat file requirements.txt pada direktori app/ untuk mencantumkan seluruh package eksternal yang diperlukan aplikasi. Dengan adanya file tersebut, dependency dapat dipasang secara eksplisit tanpa mengasumsikan package sudah tersedia pada sistem. 

**Perbaikan 2:** 
Setiap package dalam requirements.txt menggunakan operator == untuk menentukan versi secara spesifik. Penguncian versi ini bertujuan menjaga konsistensi dependency ketika aplikasi dipasang pada lingkungan yang berbeda. Selain itu, dibuat virtual environment menggunakan Python venv agar dependency aplikasi terisolasi dari package pada sistem utama.



## Factor III — Config

**Temuan 1:** Kredensial dan endpoint ditulis langsung di dalam kode
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

Pada file fixed_app.py, konfigurasi database, API key, dan endpoint payment gateway dibaca menggunakan fungsi os.getenv(), yaitu:
DATABASE_URL, PAYMENT_API_KEY, PAYMENT_API_URL

Dengan pendekatan ini, nilai konfigurasi tidak lagi ditulis secara langsung di dalam source code. Selain itu, ditambahkan validasi untuk memastikan seluruh konfigurasi wajib tersedia sebelum aplikasi dijalankan.

**Temuan 2:** Path file log menggunakan alamat absolut lokal
**Perbaikan 2:** 

Pada file fixed_app.py, lokasi file log dibaca melalui environment variable LOG_PATH menggunakan os.getenv(), dengan nilai default logs/app.log.

Pengelolaan lokasi file menggunakan pathlib.Path, sehingga path relatif dapat ditentukan berdasarkan direktori aplikasi. Selain itu, mkdir(parents=True, exist_ok=True) digunakan untuk membuat direktori penyimpanan log secara otomatis apabila belum tersedia.

Ringkasan Perubahan di fixed_app.py

Perubahan yang dilakukan dibandingkan dengan bad_app.py adalah:

1. Mengganti konfigurasi database hardcoded dengan environment variable DATABASE_URL.

2. Mengganti API key hardcoded dengan environment variable PAYMENT_API_KEY.

3. Memindahkan URL payment gateway ke environment variable PAYMENT_API_URL.

4. Mengganti path log absolut dengan konfigurasi LOG_PATH.

5. Menggunakan pathlib.Path untuk pengelolaan lokasi file log yang lebih portabel.

6. Menambahkan validasi konfigurasi wajib agar aplikasi memberikan pesan kesalahan apabila konfigurasi belum tersedia.

7. Menambahkan mekanisme logging menggunakan modul logging.

8. Menambahkan timeout dan penanganan kesalahan pada HTTP request.

9. Menghindari pencetakan informasi kredensial ke terminal maupun log aplikasi.

10. Mempertahankan bad_app.py sebagai bukti kode sebelum perbaikan.

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
