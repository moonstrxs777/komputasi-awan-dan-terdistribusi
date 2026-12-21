# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** Petir

## Factor I — Codebase

**Temuan 1: Belum terdapat bukti penerapan satu codebase untuk berbagai lingkungan deployment**
Berdasarkan pemeriksaan file bad_app.py, tidak ditemukan pelanggaran langsung terhadap prinsip Factor I — Codebase, karena faktor ini lebih berkaitan dengan pengelolaan source code menggunakan version control dan penerapannya pada lingkungan deployment. Source code proyek telah disimpan dalam repository GitHub yang memungkinkan perubahan kode dilacak melalui riwayat commit. Namun, dalam pelaksanaan tugas ini belum terdapat bukti bahwa satu codebase telah digunakan untuk beberapa lingkungan deployment yang berbeda, seperti development, testing, dan production.

**Perbaikan 1:**
Menggunakan satu repository Git sebagai sumber utama codebase.
Source code aplikasi dikelola dalam satu repository GitHub, yaitu komputasi-awan-dan-terdistribusi. Dengan menggunakan repository tersebut, seluruh anggota kelompok dapat mengakses dan mengembangkan source code yang sama. Perubahan kode dicatat melalui commit sehingga riwayat pengembangan dapat ditelusuri.

**Temuan 2: Pengelolaan versi source code perlu dipertahankan secara konsisten.**
Source code aplikasi sebelum dan sesudah perbaikan disimpan dalam file terpisah, yaitu bad_app.py dan fixed_app.py. Pemisahan ini diperlukan untuk mempertahankan kode awal sebagai bukti audit dan menyediakan versi perbaikan tanpa menghilangkan kode sebelumnya. Kedua file tetap berada dalam repository proyek yang sama sehingga perubahan dapat dikelola melalui version control.



**Perbaikan 2:**
Memisahkan versi sebelum dan sesudah perbaikan tanpa membuat repository baru
File bad_app.py dipertahankan sebagai bukti kondisi aplikasi sebelum audit, sedangkan hasil perbaikan disimpan dalam fixed_app.py. Kedua file ditempatkan dalam direktori aplikasi yang sama. Pendekatan ini menjaga keterlacakan perubahan dan memungkinkan perbandingan antara kode sebelum dan sesudah perbaikan.

Dengan demikian, pengelolaan source code telah menggunakan satu repository version control. Namun, penerapan satu codebase untuk berbagai deployment masih perlu dibuktikan melalui proses deployment pada lingkungan yang berbeda.


## Factor II — Dependencies

**Temuan 1: Dependency eksternal tidak dideklarasikan dalam file konfigurasi dependency**
Pada file bad_app.py, terdapat penggunaan library eksternal requests melalui perintah import requests. Library tersebut digunakan untuk mengirim HTTP request ke layanan payment gateway. Namun, dependency requests tidak dicantumkan dalam file deklarasi dependency. Kondisi ini menyebabkan aplikasi bergantung pada ketersediaan package di lingkungan sistem tempat aplikasi dijalankan.

**Perbaikan 1:**
Perbaikan dilakukan dengan membuat file requirements.txt pada direktori app/ untuk mencantumkan seluruh package eksternal yang diperlukan aplikasi. Dengan adanya file tersebut, dependency dapat dipasang secara eksplisit tanpa mengasumsikan package sudah tersedia pada sistem. 

**Temuan 2: Versi dependency tidak ditentukan secara eksplisit**
Pada bad_app.py, tidak terdapat informasi mengenai versi library requests yang digunakan. Tidak adanya penguncian versi dapat menyebabkan aplikasi menggunakan versi package yang berbeda ketika dijalankan pada lingkungan pengembangan dan produksi. Perbedaan versi tersebut berpotensi menimbulkan ketidakkonsistenan perilaku aplikasi maupun masalah kompatibilitas dependency.

**Perbaikan 2:** 
Setiap package dalam requirements.txt menggunakan operator == untuk menentukan versi secara spesifik. Penguncian versi ini bertujuan menjaga konsistensi dependency ketika aplikasi dipasang pada lingkungan yang berbeda. Selain itu, dibuat virtual environment menggunakan Python venv agar dependency aplikasi terisolasi dari package pada sistem utama.


## Factor III — Config

**Temuan 1: Kredensial dan endpoint ditulis langsung di dalam kode**
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

Pada file fixed_app.py, konfigurasi database, API key, dan endpoint payment gateway dibaca menggunakan fungsi os.getenv(), yaitu:
DATABASE_URL, PAYMENT_API_KEY, PAYMENT_API_URL

Dengan pendekatan ini, nilai konfigurasi tidak lagi ditulis secara langsung di dalam source code. Selain itu, ditambahkan validasi untuk memastikan seluruh konfigurasi wajib tersedia sebelum aplikasi dijalankan.

**Temuan 2: Path file log menggunakan alamat absolut lokal**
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

Berdasarkan hasil audit terhadap bad_app.py, perubahan yang dilakukan pada fixed_app.py adalah sebagai berikut:
1. Memindahkan konfigurasi database, API key, dan endpoint payment gateway ke environment variable menggunakan os.getenv().
2. Menambahkan validasi untuk memastikan seluruh konfigurasi wajib telah tersedia.
3. Mengganti path log absolut dengan konfigurasi LOG_PATH yang dapat disesuaikan.
4. Menggunakan pathlib.Path untuk pengelolaan path yang lebih portabel.
5. Menambahkan mekanisme pembuatan direktori log secara otomatis.
6. Mengganti pencatatan log manual dengan modul logging melalui file dan terminal.
7. Menambahkan timeout selama 10 detik pada HTTP request.
8. Menambahkan validasi status respons HTTP dan penanganan kesalahan menggunakan try-except.
9. Menghapus pencetakan langsung informasi kredensial database ke terminal.
   
Dengan adanya perbaikan tersebut, aplikasi menjadi lebih aman, portabel, dan mudah dikonfigurasi pada lingkungan deployment yang berbeda, serta lebih sesuai dengan prinsip Twelve-Factor App.
