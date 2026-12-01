# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

## 1.  Bukti distribusi beban (angka request per instance) dari load test horizontal.
### A. Tujuan Pengujian

Pengujian ini dilakukan untuk membuktikan bahwa Nginx sebagai Load Balancer mampu mendistribusikan request ke beberapa instance aplikasi secara merata.

Pengujian dilakukan menggunakan program `load_test.py` dengan konfigurasi sebagai berikut:

- Total request: 300
- Concurrency: 30
- Target URL: `http://localhost:8080/`
- Load Balancer: Nginx
- Metode pengujian: HTTP request secara bersamaan menggunakan Python ThreadPoolExecutor.

Program akan mengirimkan request ke Load Balancer, kemudian membaca respons aplikasi untuk mengetahui instance yang menangani setiap request.

### B. Hasil Pengujian Horizontal Scaling dengan 3 Instance

Pada pengujian pertama digunakan tiga instance aplikasi, yaitu app1, app2, dan app3.

Hasil distribusi request:

| Instance | Jumlah Request | Persentase |
|---|---:|---:|
| app1 | 100 | 33,33% |
| app2 | 100 | 33,33% |
| app3 | 100 | 33,33% |
| **Total** | **300** | **100%** |

Berdasarkan hasil pengujian, setiap instance menerima 100 request dari total 300 request yang dikirimkan.

Hal ini menunjukkan bahwa Nginx berhasil mendistribusikan request secara merata ke ketiga instance aplikasi.

### C. Hasil Pengujian Horizontal Scaling dengan 4 Instance

Pada pengujian kedua dilakukan penambahan satu instance aplikasi, yaitu app4. Dengan demikian, jumlah instance yang digunakan menjadi empat.

Hasil distribusi request:

| Instance | Jumlah Request | Persentase |
|---|---:|---:|
| app1 | 75 | 25% |
| app2 | 75 | 25% |
| app3 | 75 | 25% |
| app4 | 75 | 25% |
| **Total** | **300** | **100%** |

Berdasarkan hasil pengujian, setiap instance menerima 75 request atau 25% dari total request yang dikirimkan.

Hasil tersebut menunjukkan bahwa setelah jumlah instance ditambah menjadi empat, Nginx tetap mampu mendistribusikan request secara merata ke seluruh instance aplikasi.

### D. Analisis Hasil Pengujian

Berdasarkan kedua skenario pengujian, diperoleh hasil bahwa:

1. Pada penggunaan tiga instance, setiap instance menangani 100 request.
2. Pada penggunaan empat instance, setiap instance menangani 75 request.
3. Seluruh 300 request berhasil diproses tanpa adanya request yang gagal.
4. Penambahan jumlah instance menyebabkan beban request yang ditangani setiap instance menjadi lebih kecil.

Dengan demikian, pengujian membuktikan bahwa Horizontal Scaling dapat membantu mendistribusikan beban kerja ke beberapa instance aplikasi melalui Nginx Load Balancer.

## 2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.

Pada pengujian Horizontal Scaling digunakan tiga dan empat instance aplikasi, sedangkan pada pengujian Vertical Scaling digunakan satu instance aplikasi dengan resource yang lebih besar.

### 1. Hasil Pengujian Horizontal Scaling

Berdasarkan hasil pengujian sebelumnya, diperoleh hasil sebagai berikut:

| Indikator | 3 Instance | 4 Instance |
|---|---:|---:|
| Total request | 300 | 300 |
| Request berhasil | 300 | 300 |
| Request gagal | 0 | 0 |
| Rata-rata latency | 59,95 ms | 61,18 ms |
| P95 latency | 76,99 ms | 76,66 ms |
| Throughput | 420,27 request/detik | 405,23 request/detik |

Pada konfigurasi tiga instance, seluruh request berhasil diproses dengan rata-rata latency sebesar 59,95 ms dan throughput sebesar 420,27 request per detik. Sementara itu, pada konfigurasi empat instance, rata-rata latency sebesar 61,18 ms dan throughput sebesar 405,23 request per detik.

### 2. Hasil Pengujian Vertical Scaling

Pada pengujian Vertical Scaling digunakan satu instance aplikasi dengan kapasitas resource yang lebih besar. Seluruh 300 request diarahkan dan ditangani oleh satu instance tersebut.

Hasil pengujian:

| Indikator | 1 Instance Besar |
|---|---:|
| Total request | 300 |
| Request berhasil | 300 |
| Request gagal | 0 |
| Rata-rata latency | 2.408,30 ms |
| P95 latency | 3.075,71 ms |
| Throughput | 11,61 request/detik |

Berdasarkan hasil pengujian, seluruh 300 request berhasil diproses. Namun, rata-rata latency mencapai 2.408,30 ms dan throughput hanya sebesar 11,61 request per detik. Hal ini menunjukkan bahwa satu instance membutuhkan waktu lebih lama untuk menangani seluruh request secara bersamaan dibandingkan konfigurasi Horizontal Scaling.

### 3. Analisis Perbandingan

Berdasarkan hasil pengujian pada ketiga konfigurasi, terdapat perbedaan performa yang cukup signifikan antara Horizontal Scaling dan Vertical Scaling dalam menangani 300 request dengan concurrency sebanyak 30 thread. Perbedaan tersebut dapat dianalisis berdasarkan beberapa indikator berikut.

**a. Distribusi Beban Request**

Pada Horizontal Scaling, request didistribusikan ke beberapa instance aplikasi melalui Nginx sebagai Load Balancer. Pada konfigurasi tiga instance, setiap instance menangani 100 request atau sekitar 33,33% dari total request. Sementara itu, pada konfigurasi empat instance, setiap instance menangani 75 request atau sekitar 25% dari total request.

Pembagian tersebut menunjukkan bahwa penambahan jumlah instance dapat mengurangi jumlah request yang harus ditangani oleh masing-masing instance. Dengan demikian, beban pemrosesan tidak hanya bertumpu pada satu instance aplikasi.

Sebaliknya, pada Vertical Scaling seluruh 300 request ditangani oleh satu instance aplikasi. Kondisi ini menyebabkan seluruh beban pemrosesan terpusat pada satu instance meskipun kapasitas resource yang digunakan telah ditingkatkan.

**b. Perbandingan Waktu Respons (Latency)**

Berdasarkan hasil pengujian, Horizontal Scaling dengan tiga instance menghasilkan rata-rata latency sebesar 59,95 ms, sedangkan konfigurasi empat instance menghasilkan 61,18 ms. Kedua hasil tersebut relatif berdekatan, sehingga penambahan satu instance belum memberikan penurunan waktu respons secara signifikan.

Sementara itu, Vertical Scaling menghasilkan rata-rata latency sebesar 2.408,30 ms. Nilai tersebut jauh lebih tinggi dibandingkan kedua konfigurasi Horizontal Scaling. Hal ini menunjukkan bahwa pada simulasi yang dilakukan, satu instance dengan resource lebih besar membutuhkan waktu respons yang jauh lebih lama ketika menerima seluruh request secara bersamaan.

Perbedaan tersebut juga terlihat pada P95 latency. Horizontal Scaling menghasilkan P95 latency sebesar 76,99 ms pada tiga instance dan 76,66 ms pada empat instance. Sementara itu, Vertical Scaling mencapai 3.075,71 ms. Artinya, waktu respons pada sebagian besar request dalam pengujian Vertical Scaling jauh lebih tinggi dibandingkan Horizontal Scaling.

**c. Perbandingan Throughput**

Throughput menunjukkan jumlah request yang dapat diproses oleh sistem dalam satu detik. Pada pengujian Horizontal Scaling, konfigurasi tiga instance menghasilkan throughput sebesar 420,27 request per detik, sedangkan konfigurasi empat instance menghasilkan 405,23 request per detik.

Hasil tersebut menunjukkan bahwa konfigurasi tiga instance memiliki throughput sedikit lebih tinggi dibandingkan empat instance. Meskipun penambahan instance membuat beban request per instance menjadi lebih kecil, hal tersebut tidak secara otomatis meningkatkan kemampuan pemrosesan sistem secara keseluruhan.

Pada Vertical Scaling, throughput hanya mencapai 11,61 request per detik. Nilai ini jauh lebih rendah dibandingkan kedua konfigurasi Horizontal Scaling. Dengan demikian, berdasarkan hasil simulasi, pembagian beban ke beberapa instance memberikan kemampuan pemrosesan request yang lebih baik dibandingkan pemusatan seluruh request pada satu instance besar.

**d. Pengaruh Penambahan Jumlah Instance**

Perbandingan antara tiga dan empat instance menunjukkan bahwa penambahan jumlah instance tidak selalu menghasilkan peningkatan performa secara langsung. Pada konfigurasi empat instance, jumlah request yang diterima setiap instance berkurang dari 100 menjadi 75 request. Namun, rata-rata latency justru sedikit meningkat dari 59,95 ms menjadi 61,18 ms, sedangkan throughput menurun dari 420,27 menjadi 405,23 request per detik.

Hal ini menunjukkan bahwa peningkatan jumlah instance perlu mempertimbangkan kebutuhan beban kerja dan kapasitas sistem secara keseluruhan. Penambahan instance dapat membantu membagi beban, tetapi juga menambah komponen yang harus dikelola oleh sistem. Oleh karena itu, jumlah instance yang optimal tidak selalu merupakan jumlah yang paling banyak.

**e. Ketahanan terhadap Skenario Thundering Herd**

Skenario *Thundering Herd* terjadi ketika banyak request masuk ke sistem dalam waktu yang berdekatan sehingga menimbulkan lonjakan beban pemrosesan. Berdasarkan hasil pengujian, Horizontal Scaling menunjukkan performa yang lebih baik karena request dapat didistribusikan ke beberapa instance melalui Nginx Load Balancer.

Dengan pembagian beban tersebut, setiap instance hanya menangani sebagian dari keseluruhan request. Sebaliknya, pada Vertical Scaling seluruh request tetap bergantung pada satu instance aplikasi. Meskipun resource instance telah ditingkatkan, pemusatan beban pada satu instance masih menjadi keterbatasan dalam simulasi ini.

Namun, perlu diperhatikan bahwa seluruh konfigurasi berhasil memproses 300 request tanpa kegagalan. Oleh karena itu, hasil pengujian ini lebih menunjukkan perbedaan kemampuan performa dalam menangani lonjakan request, bukan membuktikan bahwa salah satu konfigurasi memiliki toleransi kegagalan yang lebih baik.

**f. Kesimpulan Perbandingan**

Berdasarkan keseluruhan hasil pengujian, Horizontal Scaling menunjukkan performa yang lebih unggul dibandingkan Vertical Scaling pada simulasi TicketGo. Hal ini dibuktikan melalui rata-rata latency yang lebih rendah dan throughput yang lebih tinggi pada konfigurasi tiga maupun empat instance.

Horizontal Scaling dengan tiga instance menghasilkan performa terbaik berdasarkan rata-rata latency dan throughput pada pengujian ini. Sementara itu, konfigurasi empat instance berhasil membagi beban request ke lebih banyak instance, tetapi belum menunjukkan peningkatan performa keseluruhan dibandingkan tiga instance.

Dengan demikian, Horizontal Scaling lebih sesuai untuk menangani skenario *Thundering Herd* pada simulasi ini karena memungkinkan distribusi beban pemrosesan ke beberapa instance aplikasi. Meskipun demikian, pemilihan jumlah instance tetap perlu disesuaikan dengan karakteristik beban kerja dan kebutuhan sistem agar penggunaan resource menjadi lebih efektif.

## 3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

### A. Keterbatasan Simulasi

Pada implementasi yang telah dilakukan, proses Horizontal Scaling masih dilakukan secara manual menggunakan Docker Compose dan Nginx sebagai Load Balancer.

Ketika jumlah instance ingin ditambah, pengguna harus melakukan beberapa langkah secara manual, yaitu:

1. Menambahkan service aplikasi baru pada file `docker-compose.yml`, misalnya menambahkan `app4`.
2. Menambahkan instance baru ke dalam konfigurasi `upstream` pada file `nginx.conf`.
3. Menjalankan kembali container menggunakan Docker Compose agar instance baru dapat aktif.
4. Melakukan pengujian kembali untuk memastikan instance baru dapat menerima request dari Load Balancer.

Pada simulasi ini, program `load_test.py` hanya digunakan untuk mengirimkan request dan menghitung distribusi beban pada setiap instance. Program tersebut belum memiliki kemampuan untuk memantau kondisi server secara terus-menerus atau menambah dan mengurangi instance secara otomatis.

Dengan demikian, simulasi ini belum menerapkan mekanisme Auto-Scaling seperti yang tersedia pada layanan cloud sungguhan.

### B. Perbandingan Simulasi dengan Auto-Scaling Cloud

Auto-Scaling merupakan kemampuan sistem cloud untuk menyesuaikan jumlah instance secara otomatis berdasarkan kebutuhan dan kondisi beban aplikasi.

Salah satu contohnya adalah AWS Auto Scaling Group, yang dapat menambah maupun mengurangi jumlah EC2 instance berdasarkan kebijakan scaling dan metrik yang telah ditentukan.

Perbedaan implementasi simulasi dengan Auto-Scaling cloud dapat dilihat pada tabel berikut.

| Aspek | Simulasi Docker Compose | Auto-Scaling Cloud |
|---|---|---|
| Penambahan instance | Dilakukan secara manual | Dilakukan otomatis |
| Pengurangan instance | Dilakukan secara manual | Dilakukan otomatis |
| Monitoring beban | Melalui hasil pengujian | Menggunakan monitoring metrik |
| Pemicu scaling | Keputusan pengguna | CPU, jumlah request, dan metrik lainnya |
| Health Check | Pemeriksaan manual melalui log | Pemeriksaan kesehatan otomatis |
| Pengelolaan kapasitas | Mengubah konfigurasi Docker Compose | Menggunakan Scaling Policy |
| Load Balancer | Konfigurasi upstream Nginx secara manual | Instance dapat didaftarkan dan dikeluarkan otomatis dari Load Balancer |

Pada AWS Auto Scaling Group, misalnya, ketika penggunaan CPU meningkat atau jumlah request per instance melewati target yang ditentukan, sistem dapat menambahkan instance baru secara otomatis.

Sebaliknya, ketika beban aplikasi menurun, sistem dapat mengurangi jumlah instance sesuai kebijakan yang telah dikonfigurasi.

### C. Komponen yang Dibutuhkan untuk Menerapkan Auto-Scaling

Agar proses scaling yang sebelumnya dilakukan secara manual dapat berjalan otomatis, diperlukan beberapa komponen berikut.

**1. Metric Collector (Pengumpul Metrik)**

Metric Collector merupakan komponen yang bertugas mengumpulkan informasi mengenai kondisi dan penggunaan sumber daya server secara berkala.

Metrik yang dapat dikumpulkan meliputi:

- CPU Utilization, untuk mengetahui penggunaan CPU.
- Memory Utilization, untuk mengetahui penggunaan RAM.
- Request Count, untuk mengetahui jumlah request yang diterima aplikasi.
- Response Time, untuk mengetahui waktu respons aplikasi.
- Active Connections, untuk mengetahui jumlah koneksi yang sedang aktif.

Contoh penerapannya adalah menggunakan Amazon CloudWatch untuk mengumpulkan dan memantau metrik pada instance cloud.

**2. Auto-Scaler**

Auto-Scaler merupakan komponen yang bertugas menentukan kapan sistem harus menambah atau mengurangi jumlah instance berdasarkan metrik yang telah dikumpulkan.

Auto-Scaler bekerja berdasarkan aturan atau Scaling Policy yang sudah ditentukan.

Contoh aturan scaling:

- Jika penggunaan CPU melebihi 70% selama periode tertentu, sistem menambahkan satu instance baru.
- Jika jumlah request per instance melewati batas yang ditentukan, sistem menambahkan kapasitas aplikasi.
- Jika penggunaan CPU berada di bawah 30% selama periode tertentu, sistem dapat mengurangi jumlah instance.

Dengan adanya Auto-Scaler, pengguna tidak perlu menambahkan atau menghapus instance secara manual.

**3. Health Check**

Health Check merupakan mekanisme untuk memeriksa apakah instance aplikasi masih berjalan dengan baik dan mampu menerima request.

Pemeriksaan dilakukan secara berkala untuk mengetahui kondisi setiap instance.

Jika ditemukan instance yang mengalami gangguan atau tidak memberikan respons yang sesuai, sistem dapat menandai instance tersebut sebagai tidak sehat (*unhealthy*).

Instance yang tidak sehat dapat dikeluarkan dari distribusi trafik dan digantikan dengan instance baru agar layanan tetap tersedia.

**4. Load Balancer**

Load Balancer bertugas mendistribusikan request pengguna ke seluruh instance aplikasi yang aktif dan sehat.

Dalam simulasi ini, Nginx digunakan sebagai Load Balancer dengan konfigurasi upstream yang berisi daftar instance aplikasi.

Pada sistem Auto-Scaling, Load Balancer perlu terintegrasi dengan mekanisme pengelolaan instance sehingga ketika instance baru dibuat, instance tersebut dapat didaftarkan secara otomatis tanpa harus mengubah konfigurasi secara manual.

**5. Instance Provisioning**

Instance Provisioning merupakan proses untuk membuat atau menghapus instance sesuai kebutuhan sistem.

Pada layanan AWS, proses ini dapat dilakukan menggunakan EC2 Auto Scaling Group.

Ketika Auto-Scaler memutuskan untuk menambah kapasitas, Instance Provisioning akan membuat instance baru. Sebaliknya, ketika kapasitas sudah berlebihan, sistem dapat mengurangi jumlah instance sesuai kebijakan yang ditentukan.

**6. Scaling Policy**

Scaling Policy merupakan aturan yang menentukan kapan sistem harus melakukan penambahan atau pengurangan instance.

Contohnya adalah menentukan batas minimum dan maksimum instance, target penggunaan CPU, serta periode pengamatan sebelum scaling dilakukan.

Scaling Policy juga membantu mencegah sistem terlalu sering menambah dan mengurangi instance akibat perubahan beban yang hanya berlangsung sesaat.

### D. Alur Kerja Auto-Scaling Otomatis

Berikut merupakan gambaran proses yang diperlukan agar simulasi manual dapat dikembangkan menjadi sistem Auto-Scaling otomatis.

1. Pengguna mengirimkan request ke aplikasi.
2. Metric Collector mengumpulkan metrik penggunaan CPU, RAM, dan jumlah request.
3. Auto-Scaler mengevaluasi metrik berdasarkan Scaling Policy.
4. Jika beban melewati batas yang telah ditentukan, Auto-Scaler meminta Instance Provisioning untuk menambahkan instance baru.
5. Instance baru dibuat dan diperiksa menggunakan Health Check.
6. Setelah dinyatakan sehat, instance didaftarkan ke Load Balancer agar dapat menerima request.
7. Ketika beban aplikasi menurun, Auto-Scaler dapat mengurangi jumlah instance sesuai kebijakan yang telah ditentukan.

Dengan mekanisme tersebut, penambahan dan pengurangan instance dapat berjalan otomatis tanpa memerlukan campur tangan manusia.

### E. Kesimpulan

Berdasarkan implementasi yang dilakukan, keterbatasan utama simulasi ini adalah proses penambahan dan pengurangan instance masih dilakukan secara manual melalui Docker Compose dan konfigurasi Nginx.

Berbeda dengan sistem Auto-Scaling cloud seperti AWS Auto Scaling Group, sistem cloud dapat menyesuaikan kapasitas aplikasi secara otomatis berdasarkan metrik penggunaan sumber daya dan kebijakan scaling yang telah ditentukan.

Agar simulasi ini dapat dikembangkan menjadi sistem Auto-Scaling, diperlukan beberapa komponen, yaitu Metric Collector, Auto-Scaler, Health Check, Load Balancer, Instance Provisioning, dan Scaling Policy.

Dengan adanya komponen tersebut, sistem dapat memantau kondisi aplikasi, mendeteksi peningkatan maupun penurunan beban, serta menambah atau mengurangi instance secara otomatis.

Dengan demikian, simulasi yang dibuat telah menerapkan konsep dasar Horizontal Scaling, tetapi belum sepenuhnya menerapkan mekanisme Auto-Scaling seperti pada infrastruktur cloud sebenarnya.

### Referensi

- [AWS Documentation - Dynamic Scaling for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scale-based-on-demand.html)
- [AWS Documentation - Health Checks for Auto Scaling Groups](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-checks-overview.html)
- [AWS Documentation - Load Balancer Integration with Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html)

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).
