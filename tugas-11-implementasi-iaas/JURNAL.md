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

# Log Penggunaan AI — Tugas 11

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 05/12/2026 | ChatGPT | Bagaimana pembagian tugas untuk proyek Implementasi IaaS yang dikerjakan oleh 3 orang? | Memberikan gambaran pembagian pekerjaan menjadi Docker & Infrastructure, Provisioning & Automation, serta Dokumentasi & Repository. | Pembagian pekerjaan ditentukan berdasarkan kebutuhan proyek dan kemampuan masing-masing anggota kelompok. |
| 05/12/2026 | ChatGPT | Bagaimana membuat Dockerfile menggunakan Ubuntu 22.04 untuk menjalankan backup otomatis? | Penggunaan Ubuntu 22.04 sebagai base image dengan tambahan instalasi cron dan rsync. | Mengimplementasikan Dockerfile dan menyesuaikan konfigurasi dengan struktur folder proyek. |
| 05/12/2026 | Claude | Bagaimana membuat script provision.sh untuk backup otomatis setiap 1 menit? | Memberikan contoh konfigurasi cron, penggunaan rsync, pembuatan direktori, dan pencatatan log. | Mengembangkan script `provision.sh` sesuai kebutuhan skenario backup otomatis kelompok. |
| 06/12/2026 | Claude | Bagaimana mengatasi error saat build dan menjalankan container Docker? | Mengidentifikasi beberapa kemungkinan penyebab, seperti package yang belum sesuai, lokasi file, permission, dan format line ending. | Memeriksa konfigurasi Dockerfile dan script, kemudian melakukan perbaikan hingga container berhasil dijalankan. |
| 06/12/2026 | ChatGPT | Bagaimana menjalankan container dan memastikan backup otomatis bekerja? | Menjelaskan penggunaan perintah Docker serta langkah pengujian cron dan hasil sinkronisasi file. | Menjalankan container, menambahkan file baru, mengubah data sumber, dan memeriksa hasil backup secara langsung. |
| 06/12/2026 | ChatGPT | Bukti apa saja yang perlu diambil untuk menunjukkan backup otomatis berhasil? | Memberikan daftar dokumentasi yang mencakup proses build, container running, provisioning log, konfigurasi cron, dan hasil backup. | Mendokumentasikan sembilan tahapan implementasi melalui screenshot dan mengunggahnya ke folder `bukti/` di GitHub. |
| 06/12/2026 | ChatGPT | Jelaskan konsep IaaS, perbedaan Docker Container dengan VM, serta estimasi biaya AWS EC2. | Memberikan penjelasan mengenai konsep IaaS, isolasi kernel, overhead, serta perkiraan spesifikasi dan biaya cloud. | Menyusun pembahasan berdasarkan hasil implementasi dan menyesuaikannya dengan pertanyaan analisis tugas. |
| 06/12/2026 | ChatGPT | Bagaimana menyusun jurnal proses, README, dan mengatasi masalah Git ketika push ditolak? | Memberikan panduan penyusunan dokumentasi serta langkah pemeriksaan dan penyelesaian konflik Git. | Menyusun jurnal dan README berdasarkan hasil pengerjaan serta memperbaiki repository sebelum melakukan push ke GitHub. |

**Catatan:** ChatGPT dimanfaatkan sebagai alat bantu dalam memahami materi, mencari solusi kendala teknis, dan menyusun dokumentasi. Kode disesuaikan dengan kebutuhan proyek, sedangkan proses build, pengujian container, verifikasi backup, dan pengelolaan repository dilakukan secara langsung oleh anggota kelompok.
