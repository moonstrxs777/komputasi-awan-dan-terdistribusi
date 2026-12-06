# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

## 1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.

Skenario implementasi backup otomatis pada Tugas 11 termasuk dalam kategori **Infrastructure as a Service (IaaS)** karena pengguna memiliki kendali untuk mengelola dan mengonfigurasi lingkungan server secara mandiri. Dalam implementasi ini, Docker digunakan untuk menyimulasikan lingkungan VM Linux menggunakan Ubuntu 22.04 sebagai sistem operasi.

Pengguna bertanggung jawab melakukan provisioning server melalui file `Dockerfile` dan `provision.sh`. Proses tersebut meliputi instalasi tools yang dibutuhkan, konfigurasi direktori, pengaturan cron, serta menjalankan proses backup otomatis menggunakan `rsync` setiap satu menit.

Pada model IaaS, pembagian tanggung jawab antara penyedia layanan cloud dan pengguna adalah sebagai berikut:

| Komponen | Penanggung Jawab |
|---|---|
| Hardware fisik | Penyedia Cloud |
| Infrastruktur jaringan | Penyedia Cloud |
| Virtualisasi / VM | Penyedia Cloud |
| Sistem Operasi (OS) | Pengguna |
| Instalasi dan konfigurasi runtime/tools | Pengguna |
| Aplikasi dan script | Pengguna |
| Data dan proses backup | Pengguna |

Pada implementasi ini, pengguna mengelola lingkungan Ubuntu 22.04, memasang `cron` dan `rsync`, serta mengatur script backup agar berjalan secara otomatis. Hal tersebut menunjukkan adanya tanggung jawab pengguna dalam mengelola sistem operasi dan aplikasi yang berjalan di dalam lingkungan server.

**Perbedaan dengan PaaS dan SaaS:**

- **IaaS (Infrastructure as a Service):** Penyedia cloud menyediakan infrastruktur virtual, sedangkan pengguna bertanggung jawab mengelola sistem operasi, runtime, aplikasi, dan data. Contoh: AWS EC2.
- **PaaS (Platform as a Service):** Penyedia cloud mengelola infrastruktur, sistem operasi, dan runtime. Pengguna lebih berfokus pada pengembangan serta deployment aplikasi. Contoh: Google App Engine.
- **SaaS (Software as a Service):** Penyedia menyediakan aplikasi siap pakai, sehingga pengguna cukup menggunakan aplikasi tanpa perlu mengelola server, sistem operasi, maupun runtime. Contoh: Google Drive.

**Kesimpulan:**

Skenario ini dikategorikan sebagai simulasi IaaS karena pengguna melakukan konfigurasi lingkungan server secara mandiri, mulai dari penggunaan Ubuntu 22.04, instalasi tools, hingga pengaturan otomatisasi backup. Pengguna tidak hanya menggunakan aplikasi yang sudah tersedia, tetapi juga mengelola lingkungan tempat aplikasi tersebut dijalankan.

Meskipun menggunakan Docker, implementasi ini tetap menggambarkan konsep pengelolaan infrastruktur secara mandiri. Namun, Docker di sini merupakan simulasi lingkungan server, bukan VM cloud sungguhan seperti AWS EC2.

## 2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).

Docker Container dan Virtual Machine (VM) merupakan dua teknologi virtualisasi yang digunakan untuk menjalankan aplikasi dalam lingkungan terisolasi. Namun, keduanya memiliki perbedaan dalam cara kerja, penggunaan kernel, kebutuhan resource, dan tingkat isolasi.

### A. Perbedaan Docker Container dan VM

| Aspek | Docker Container | VM Sungguhan |
|---|---|---|
| Kernel | Berbagi kernel dengan sistem operasi host | Memiliki kernel sendiri |
| Sistem Operasi | Menggunakan kernel host dengan filesystem dan user space sendiri | Memiliki OS guest secara lengkap |
| Isolasi | Menggunakan namespaces dan cgroups | Menggunakan hypervisor untuk virtualisasi hardware |
| Overhead | Lebih ringan karena tidak menjalankan kernel sendiri | Lebih besar karena menjalankan OS guest sendiri |
| Penggunaan RAM | Relatif lebih hemat | Relatif lebih besar |
| Waktu Startup | Umumnya lebih cepat | Umumnya membutuhkan waktu lebih lama |
| Fleksibilitas OS | Bergantung pada kompatibilitas kernel host | Dapat menjalankan OS dan kernel yang berbeda dari host |

### B. Perbedaan Isolasi Kernel

Pada Docker Container, setiap container tidak memiliki kernel sendiri. Container menggunakan kernel yang sama dengan sistem operasi host. Docker memanfaatkan mekanisme seperti namespaces untuk memisahkan proses dan cgroups untuk membatasi penggunaan resource.

Dalam implementasi Tugas 11, Dockerfile menggunakan Ubuntu 22.04 sebagai base image:

`FROM ubuntu:22.04`

Ubuntu tersebut menyediakan lingkungan user space di dalam container, tetapi tidak menjalankan kernel Ubuntu tersendiri. Kernel yang digunakan tetap berasal dari lingkungan Linux tempat Docker berjalan.

Sementara itu, pada VM sungguhan, setiap VM memiliki sistem operasi guest dan kernel sendiri. Dengan demikian, pengguna dapat melakukan konfigurasi kernel secara lebih bebas tanpa harus menggunakan kernel yang sama dengan host.

### C. Perbedaan Overhead

Docker Container memiliki overhead yang relatif lebih kecil karena tidak perlu menjalankan sistem operasi dan kernel secara terpisah. Hal ini membuat container lebih hemat resource dan cocok untuk menjalankan beberapa aplikasi atau layanan dalam satu server.

Sebaliknya, VM membutuhkan resource lebih besar karena setiap VM menjalankan sistem operasi guest sendiri. Selain aplikasi, VM juga membutuhkan resource untuk menjalankan kernel dan layanan sistem operasinya.

### D. Penggunaan Container dan VM

**Docker Container lebih cocok digunakan untuk:**
- Menjalankan aplikasi web dan backend.
- Deployment aplikasi secara cepat dan konsisten.
- Menjalankan beberapa layanan dalam satu server.
- Pengembangan aplikasi menggunakan lingkungan yang sama.
- Menghemat penggunaan CPU dan RAM.

**VM Sungguhan lebih cocok digunakan untuk:**
- Menjalankan sistem operasi yang berbeda dari host.
- Membutuhkan kernel Linux dengan konfigurasi khusus.
- Melakukan pengaturan kernel secara mandiri.
- Menjalankan aplikasi yang membutuhkan lingkungan OS tersendiri.
- Membutuhkan isolasi sistem operasi yang lebih kuat.

### E. Keterbatasan Simulasi Docker dalam Merepresentasikan IaaS Asli

Pada Tugas 11, Docker digunakan untuk menyimulasikan lingkungan VM Linux dengan Ubuntu 22.04. Simulasi ini sudah dapat menunjukkan proses provisioning server, instalasi tools, konfigurasi cron, serta pelaksanaan backup otomatis menggunakan rsync.

Namun, simulasi Docker belum sepenuhnya merepresentasikan IaaS asli karena container masih menggunakan kernel dari host. Beberapa keterbatasannya adalah:

1. **Tidak dapat menggunakan kernel Linux custom secara mandiri.**

   Jika perusahaan membutuhkan kernel Linux dengan versi atau konfigurasi khusus, Docker Container biasa tidak dapat menyediakan kernel tersendiri karena masih berbagi kernel dengan host. Untuk kebutuhan tersebut, VM sungguhan lebih sesuai.

2. **Tidak dapat menjalankan kernel sistem operasi yang berbeda secara langsung.**

   Misalnya, perusahaan ingin menjalankan Windows Server di atas host Linux. Docker Container biasa tidak dapat menjalankan kernel Windows secara langsung karena container harus menggunakan kernel yang kompatibel dengan host. VM dapat digunakan untuk kebutuhan tersebut.

3. **Isolasi tidak sepenuhnya sama dengan VM.**

   Container menggunakan kernel yang sama sehingga memiliki batas isolasi yang berbeda dengan VM. Pada VM, sistem operasi guest memiliki kernel sendiri sehingga pemisahan lingkungan sistem operasinya lebih mandiri.

4. **Tidak menggambarkan seluruh infrastruktur cloud.**

   Simulasi ini belum mencakup pengelolaan virtualisasi, jaringan virtual, IP publik, penyimpanan cloud, dan pengaturan keamanan seperti yang tersedia pada layanan IaaS sungguhan, misalnya AWS EC2.

### Kesimpulan

Docker Container dan VM memiliki fungsi yang sama-sama menyediakan lingkungan terisolasi untuk menjalankan aplikasi, tetapi cara kerjanya berbeda. Docker lebih ringan dan efisien karena berbagi kernel dengan host, sedangkan VM memiliki kernel dan sistem operasi guest sendiri sehingga memberikan fleksibilitas pengelolaan sistem operasi yang lebih luas.

Dalam Tugas 11, Docker sudah cukup untuk menyimulasikan proses provisioning dan otomatisasi backup pada server Linux. Namun, apabila perusahaan membutuhkan kernel Linux custom, sistem operasi yang berbeda dari host, atau pengelolaan sistem operasi secara penuh, penggunaan VM sungguhan lebih sesuai dibandingkan Docker Container.

## 3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

Apabila implementasi Tugas 11 diterapkan pada infrastruktur cloud sungguhan, salah satu layanan yang dapat digunakan adalah **Amazon EC2 (Elastic Compute Cloud)** dari AWS. Amazon EC2 menyediakan server virtual yang dapat dikonfigurasi sesuai kebutuhan, mulai dari CPU, RAM, sistem operasi, hingga kapasitas penyimpanan.

### A. Estimasi Spesifikasi VM

Berdasarkan kebutuhan sistem backup otomatis pada Tugas 11, server tidak membutuhkan spesifikasi yang terlalu tinggi karena hanya menjalankan proses backup menggunakan cron dan rsync.

Berikut estimasi spesifikasi VM yang dibutuhkan:

| Komponen | Spesifikasi |
|---|---|
| Cloud Provider | Amazon Web Services (AWS) |
| Layanan | Amazon EC2 |
| Sistem Operasi | Ubuntu Server 22.04 LTS |
| Instance Type | t3.micro |
| vCPU | 2 vCPU |
| RAM | 1 GB |
| Storage | 10–20 GB SSD (EBS) |
| Software | Docker, cron, rsync |
| Fungsi | Menjalankan backup otomatis setiap 1 menit |

Instance t3.micro sudah cukup untuk kebutuhan backup sederhana dengan jumlah data dan aktivitas yang relatif kecil. Apabila jumlah data semakin besar atau terdapat beberapa layanan yang berjalan bersamaan, instance t3.small dengan RAM 2 GB dapat dipertimbangkan.

### B. Estimasi Biaya AWS EC2

Untuk memperkirakan biaya deployment, digunakan asumsi penggunaan instance Linux dengan skema pembayaran On-Demand selama 730 jam per bulan.

Berikut estimasi biaya penggunaan AWS EC2:

| Instance | vCPU | RAM | Harga/Jam | Estimasi/Bulan |
|---|---:|---:|---:|---:|
| t3.micro | 2 | 1 GB | $0,0132 | $9,64 |
| t3.small | 2 | 2 GB | $0,0264 | $19,27 |

Dengan asumsi kurs Rp16.000 per USD, estimasi biaya menjadi:

| Instance | Estimasi Biaya/Bulan |
|---|---:|
| t3.micro | ± Rp154.176 |
| t3.small | ± Rp308.352 |

Perhitungan tersebut merupakan estimasi biaya komputasi EC2 saja. Biaya tambahan seperti penyimpanan EBS, alamat IP publik, transfer data, dan pajak belum termasuk dalam perhitungan.

### C. Penggunaan AWS Free Tier

AWS menyediakan program Free Tier yang memungkinkan pengguna mencoba layanan cloud dengan biaya gratis atau menggunakan kredit yang diberikan, sesuai ketentuan yang berlaku.

Ketentuan Free Tier bergantung pada waktu pembuatan akun:

- Akun yang dibuat sebelum 15 Juli 2025 dapat memperoleh penggunaan instance yang memenuhi syarat, seperti t2.micro atau t3.micro, selama 12 bulan dengan batas penggunaan tertentu.
- Akun yang dibuat mulai 15 Juli 2025 mendapatkan kredit awal sebesar $100 dan berkesempatan memperoleh tambahan kredit hingga $100. Program Free Tier baru berlangsung maksimal 6 bulan atau sampai kredit habis.

Instance yang dapat digunakan dan ketentuan penggunaan gratis tetap bergantung pada region serta kelayakan akun.

Informasi lebih lanjut dapat dilihat melalui situs resmi AWS: https://aws.amazon.com/free/

### D. Rekomendasi Instance

Berdasarkan kebutuhan implementasi backup otomatis pada Tugas 11, berikut rekomendasi instance yang dapat digunakan:

1. **t3.micro:** Cocok untuk menjalankan sistem backup sederhana dengan ukuran data relatif kecil serta proses cron dan rsync.
2. **t3.small:** Cocok apabila server menjalankan beberapa layanan tambahan atau memiliki aktivitas backup yang lebih besar.

Untuk implementasi ini, t3.micro sudah cukup karena sistem hanya menjalankan proses backup otomatis menggunakan cron dan rsync setiap satu menit.

### Kesimpulan

Apabila sistem backup otomatis pada Tugas 11 diterapkan pada VM cloud sungguhan, AWS EC2 dapat digunakan sebagai penyedia infrastruktur server. Spesifikasi t3.micro dengan 2 vCPU dan RAM 1 GB sudah cukup untuk menjalankan kebutuhan dasar sistem backup.

Jika penggunaan sudah melewati batas Free Tier atau kredit gratis, estimasi biaya komputasi yang diperlukan sekitar Rp154.176 per bulan untuk t3.micro dan Rp308.352 per bulan untuk t3.small, dengan asumsi penggunaan 730 jam per bulan dan kurs Rp16.000 per USD.

Dengan demikian, implementasi backup otomatis ini dapat dijalankan pada infrastruktur cloud dengan spesifikasi yang relatif rendah dan biaya operasional yang cukup terjangkau.


## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
