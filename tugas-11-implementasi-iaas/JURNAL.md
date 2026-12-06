# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: Backup otomatis terjadwal menggunakan cron dan rsync.

Alasan: Skenario ini dipilih karena backup data merupakan salah satu kebutuhan penting dalam pengelolaan infrastruktur server. Dengan adanya otomatisasi, proses pencadangan dapat berjalan secara berkala tanpa harus dilakukan secara manual.

Implementasi: Menggunakan Docker dengan base image Ubuntu 22.04. Script provision.sh digunakan untuk membuat direktori sumber dan tujuan backup, mengatur cron agar menjalankan rsync setiap 1 menit, serta menjalankan backup pertama secara langsung.

## Kendala saat build/run
- Memastikan Dockerfile berhasil membangun image Ubuntu 22.04 beserta instalasi cron dan rsync.

- Memastikan script provision.sh memiliki permission executable agar dapat dijalankan ketika container dimulai.

- Memastikan cron daemon berjalan di dalam container sehingga proses backup dapat dilakukan secara otomatis sesuai jadwal.

- Memastikan container tetap berjalan agar proses cron dan backup periodik tidak berhenti.

- Memastikan direktori sumber dan tujuan backup sudah sesuai sehingga file dapat disalin dengan benar.

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/):
Seluruh proses implementasi telah didokumentasikan melalui screenshot yang disimpan di folder `bukti/`, dengan rincian sebagai berikut:

1. **1-Build-image:** Membuktikan proses build Docker image menggunakan Ubuntu 22.04 berhasil dilakukan.
2. **2-Docker-image:** Membuktikan image `foodgo-custom-vm:latest` berhasil dibuat dan tersimpan.
3. **3-Container-running:** Membuktikan container `iaas-backup` berhasil dijalankan.
4. **4-Provisioning-log:** Membuktikan proses provisioning berhasil, termasuk persiapan direktori, backup awal, dan menjalankan cron daemon.
5. **5-Cron-configuration:** Membuktikan konfigurasi cron berhasil dibuat dengan jadwal backup setiap 1 menit.
6. **6-Backup file:** Membuktikan file `data_pelanggan.csv` dan `laporan_keuangan.csv` berhasil disalin ke direktori backup.
7. **7-Backup otomatis:** Membuktikan file baru `uji2.txt` berhasil ikut ter-backup secara otomatis.
8. **8-Perubahan isi file:** Membuktikan perubahan data pada file sumber berhasil disinkronkan ke file backup. Hasil pengecekan menggunakan perintah `diff` menunjukkan tidak terdapat perbedaan isi file.
9. **9-Log aktivitas backup berulang:** Membuktikan proses backup berjalan secara periodik setiap 1 menit berdasarkan catatan aktivitas rsync.

Secara keseluruhan, sistem backup otomatis berhasil diimplementasikan dan diuji. Proses pencadangan dapat berjalan secara terjadwal menggunakan cron dan rsync tanpa perlu dilakukan secara manual. Seluruh bukti pelaksanaan tersedia di folder `bukti/`.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
