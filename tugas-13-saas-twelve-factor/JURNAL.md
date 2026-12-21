# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang:

  Pada pemeriksaan awal, pelanggaran yang ditemukan adalah penggunaan dependency requests yang belum dicantumkan secara eksplisit dalam file requirements.txt, serta konfigurasi database (DATABASE_URL) dan API key (PAYMENT_API_KEY) yang ditulis langsung (hardcoded) di dalam kode.

  Setelah dilakukan pemeriksaan dan diskusi ulang, ditemukan pelanggaran lainnya, yaitu URL payment gateway yang masih ditulis langsung di dalam fungsi, serta penggunaan path absolut /Users/developer-a/foodgo/logs/app.log yang bergantung pada struktur direktori komputer developer.
 
  Selain itu, dilakukan peninjauan terhadap Factor I — Codebase untuk memastikan bahwa pengembangan aplikasi menggunakan satu codebase yang dikelola melalui version control dan dapat digunakan untuk beberapa lingkungan deployment.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`:

  Adapun kendala yang dihadapi saat membuat `fixed_app.py` adalah belum memahami cara memindahkan konfigurasi yang sebelumnya ditulis langsung di dalam kode menjadi environment variable, serta memastikan aplikasi tetap dapat berjalan setelah dilakukan perubahan.

  Sehingga pada awalnya, terdapat kesulitan dalam menyiapkan file requirements.txt, menentukan lokasi file yang benar, dan memastikan dependency terpasang pada virtual environment yang digunakan.

  Selain itu, proses pengujian juga mengalami beberapa kendala, seperti menjalankan file Python dari direktori yang tidak sesuai dan menemukan pesan kesalahan ketika environment variable wajib belum diatur.

  Setelah dilakukan perbaikan dan pengujian ulang, aplikasi berhasil dijalankan menggunakan konfigurasi environment variable. Pemeriksaan sintaks menggunakan py_compile berhasil, aplikasi dapat menghasilkan log, dan pemeriksaan dependency menggunakan pip check menunjukkan bahwa tidak ditemukan dependency yang bermasalah.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 19 Desember 2026 | ChatGPT | Bagaimana konsep dasar Factor I, II, dan III dalam Twelve-Factor App? | Memberikan gambaran mengenai prinsip codebase, dependencies, dan config. | Digunakan sebagai referensi untuk memahami materi audit. |
| 19 Desember 2026 | ChatGPT | Bagaimana pembagian tugas audit untuk tiga anggota kelompok? | Memberikan alternatif pembagian tanggung jawab kelompok. | Disesuaikan melalui diskusi kelompok. |
| 20 Desember 2026 | ChatGPT | Apa saja aspek yang perlu diperhatikan dalam audit aplikasi Python berdasarkan Twelve-Factor App? | Memberikan gambaran mengenai pengelolaan dependency dan konfigurasi aplikasi. | Dijadikan acuan dalam pemeriksaan source code. |
| 20 Desember 2026 | ChatGPT | Bagaimana penerapan environment variable dan pengelolaan path yang portabel pada Python? | Memberikan referensi penggunaan os.getenv() dan pathlib.Path. | Referensi disesuaikan dengan kebutuhan dan struktur aplikasi. |
| 21 Desember 2026 | ChatGPT | Apa saja poin penting dalam penyusunan ringkasan perubahan dan hasil audit? | Memberikan saran mengenai struktur dan poin pembahasan ringkasan audit. | Digunakan sebagai bahan penyusunan dan penyesuaian laporan berdasarkan hasil audit serta implementasi kode. |
