# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang:

  Pada pemeriksaan awal, pelanggaran yang ditemukan adalah penggunaan dependency requests yang belum dicantumkan secara eksplisit dalam file requirements.txt, serta konfigurasi database (DATABASE_URL) dan API key (PAYMENT_API_KEY) yang ditulis langsung (hardcoded) di dalam kode.

  Setelah dilakukan pemeriksaan dan diskusi ulang, ditemukan pelanggaran lainnya, yaitu URL payment gateway yang masih ditulis langsung di dalam fungsi, serta penggunaan path absolut /Users/developer-a/foodgo/logs/app.log yang bergantung pada struktur direktori komputer developer.
 
  Selain itu, dilakukan peninjauan terhadap Factor I — Codebase untuk memastikan bahwa pengembangan aplikasi menggunakan satu codebase yang dikelola melalui version control dan dapat digunakan untuk beberapa lingkungan deployment.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
