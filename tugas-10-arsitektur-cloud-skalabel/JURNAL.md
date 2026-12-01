# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Kendala saat konfigurasi upstream: Pada awal menjalankan docker compose di cmd, muncul pesan error service "nginx" depends on undefined service "app4". Hal ini terjadi karena nama app4 sudah ditambahkan pada bagian depends_on, tetapi konfigurasi service app4 belum tersedia di dalam file docker-compose.yml. Setelah app4 berhasil ditambahkan dan container berstatus running, hasil pengujian CURL belum langsung menunjukkan bahwa request diterima oleh app4. Setelah dilakukan pemeriksaan, diketahui bahwa app4 juga harus dimasukkan ke dalam blok upstream pada konfigurasi nginx.conf. Setelah konfigurasi diperbarui dan Nginx dijalankan ulang, app4 mulai menerima request.

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance:

Pengujian menggunakan 3 instance (app1, app2, app3), total 300 request dengan concurrency sebanyak 30, hasilnya sebagai berikut:

| Instance | Jumlah Request | Persentase |
|---|---:|---:|
| app1 | 100 | 33,33% |
| app2 | 100 | 33,33% |
| app3 | 100 | 33,33% |
| Total | 300 | 100% |

Statistik pengujian:

| Parameter | Hasil |
|---|---:|
| Total Request | 300 |
| Request Berhasil | 300 |
| Request Gagal | 0 |
| Concurrency | 30 |
| Waktu Pengujian | 0,71 detik |
| Rata-rata Latency | 59,95 ms |
| P95 Latency | 76,99 ms |
| Throughput | 429,27 request/detik |

Berdasarkan hasil pengujian, nginx berhasil mendistribusikan seluruh request secara merata ke tiga instance aplikasi. Masing-masing instance menangani 100 request atau sekitar 33,33% dari total request. Seluruh request berhasil diproses tanpa mengalami kegagalan.

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance:

  Pengujian menggunakan 4 instance (app1, app2, app3, app4), total 300 request dengan concurrency sebanyak 30, hasilnya sebagai berikut:

| Instance | Jumlah Request | Persentase |
|---|---:|---:|
| app1 | 75 | 25% |
| app2 | 75 | 25% |
| app3 | 75 | 25% |
| app4 | 75 | 25% |
| Total | 300 | 100% |

Statistik Pengujian:

| Parameter | Hasil |
|---|---:|
| Total Request | 300 |
| Request Berhasil | 300 |
| Request Gagal | 0 |
| Concurrency | 30 |
| Waktu Pengujian | 0,74 detik |
| Rata-rata Latency | 61,18 ms |
| P95 Latency | 76,66 ms |
| Throughput | 405,23 request/detik |

  Penambahan app4 berhasil memperluas distribusi beban ke empat instance aplikasi. Masing-masing instance menangani 75 request atau 25% dari total request. Seluruh request berhasil diproses tanpa kegagalan. Penambahan menjadi empat instance menghasilkan distribusi request yang lebih terbagi. Namun, throughput mengalami sedikit penurunan dari 429,27 menjadi 405,23 request/detik.

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal:

  Pengujian Vertical Scaling dilakukan menggunakan satu instance aplikasi dengan alokasi resource CPU maksimal 2 core dan RAM 1 GB. Sebelum pengujian dilakukan, konfigurasi resource diverifikasi menggunakan perintah docker inspect. Hasil pemeriksaan menunjukkan bahwa container memiliki batas CPU sebesar 2 core dan RAM sebesar 1073741824 byte. Pengujian dilakukan sama yaitu menggunakan 300 request dengan concurrency sebanyak 30. Berikut table perbandingan latensi dan kegagalab req:

| Parameter | Horizontal 3 Instance | Horizontal 4 Instance | Vertical 1 Instance |
|---|---:|---:|---:|
| Total Request | 300 | 300 | 300 |
| Request Berhasil | 300 | 300 | 300 |
| Request Gagal | 0 | 0 | 0 |
| Rata-rata Latensi | 59,95 ms | 61,18 ms | 2.408,30 ms |
| P95 Latensi | 76,99 ms | 76,66 ms | 3.075,71 ms |
| Throughput | 429,27 req/s | 405,23 req/s | 11,61 req/s |

Ketiga skenario berhasil memproses seluruh request tanpa kegagalan. Vertical scaling menghasilkan rata-rata latensi 2.408,30 ms, jauh lebih tinggi dibandingkan horizontal scaling 3 instance (59,95 ms) dan 4 instance (61,18 ms). Throughput Vertical Scaling juga lebih rendah, yaitu 11,61 request/detik.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

# LOG PENGGUNAAN AI — TUGAS 10

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 29/11/2026 | ChatGPT | Bagaimana cara memahami dan melengkapi aplikasi Python untuk simulasi load balancing? | Memberikan penjelasan mengenai fungsi ID instance, response HTTP, dan cara aplikasi menunjukkan instance yang menangani request. | Memahami alur kode yang digunakan, kemudian menyesuaikan bagian pengujian dengan kebutuhan tugas. |
| 29/11/2026 | ChatGPT | Apa fungsi konfigurasi Docker Compose dan Nginx pada tugas ini? | Menjelaskan hubungan antara container aplikasi, Docker Compose, dan Nginx sebagai Load Balancer. | Menggunakan penjelasan untuk memahami susunan container dan memeriksa konfigurasi proyek. |
| 30/11/2026 | ChatGPT | Bagaimana cara memeriksa konfigurasi upstream pada Nginx? | Memberikan gambaran mengenai penggunaan upstream untuk menghubungkan beberapa backend aplikasi. | Menyesuaikan daftar backend dengan instance yang digunakan dalam pengujian. |
| 01/12/2026 | ChatGPT | Apa yang perlu diperiksa ketika menambahkan app4 tetapi belum menerima request? | Menyarankan pemeriksaan pada daftar backend Nginx, service Docker Compose, dan koneksi antar-container. | Memeriksa konfigurasi yang sudah dibuat, melakukan penyesuaian, dan menguji kembali distribusi request. |
| 01/12/2026 | ChatGPT | Bagaimana cara mengetahui apakah pembagian request pada 3 dan 4 instance sudah berjalan dengan baik? | Menjelaskan penggunaan jumlah request yang diterima setiap instance sebagai salah satu indikator distribusi beban. | Menggunakan hasil program `load_test.py` dan membandingkan jumlah request dari setiap instance. |
| 01/12/2026 | ChatGPT | Apa saja perbedaan yang dapat diamati dari pengujian Horizontal Scaling dan Vertical Scaling? | Menjelaskan beberapa aspek perbandingan, seperti jumlah instance, throughput, latency, dan pembagian beban. | Mengolah hasil pengujian kelompok menjadi tabel perbandingan dan melakukan analisis berdasarkan data yang diperoleh. |
| 01/12/2026 | ChatGPT | Apa perbedaan penambahan instance secara manual dengan mekanisme Auto-Scaling pada cloud? | Menjelaskan konsep scaling otomatis berdasarkan metrik serta komponen pendukung seperti Metric Collector, Auto-Scaler, dan Health Check. | Menghubungkan penjelasan dengan keterbatasan simulasi Docker Compose dan mengembangkan pembahasan pada dokumentasi tugas. |
| 01/12/2026 | ChatGPT | Apa saja hal penting yang perlu dicantumkan dalam dokumentasi hasil pengujian arsitektur cloud yang skalabel? | Memberikan saran mengenai penyajian hasil pengujian, konfigurasi, analisis, dan kesimpulan agar dokumentasi lebih mudah dipahami. | Menyusun dokumentasi berdasarkan struktur proyek, hasil pengujian, dan bukti screenshot yang telah dikumpulkan. |

**Catatan:** AI digunakan sebagai sarana diskusi dan referensi untuk memahami konsep, memeriksa kemungkinan kesalahan, serta memperoleh sudut pandang tambahan selama pengerjaan. Implementasi konfigurasi, penyesuaian kode, pelaksanaan pengujian, dan analisis hasil dilakukan berdasarkan pengerjaan serta pemahaman anggota kelompok.
