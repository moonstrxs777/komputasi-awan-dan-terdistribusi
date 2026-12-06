# Simulasi "VM Linux kustom" - pakai base image OS penuh, BUKAN slim/alpine,
# supaya mendekati pengalaman provisioning VM (banyak tool tersedia).
FROM ubuntu:22.04

# Install tool yang dibutuhkan script backup: cron (penjadwal) dan rsync (penyalin)
RUN apt-get update && apt-get install -y cron rsync && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

# Data sumber yang akan di-backup
COPY data/ /opt/data/

COPY provision.sh .
RUN chmod +x provision.sh

# Simulasi user-data script: provision.sh jalan otomatis saat container start
ENTRYPOINT ["./provision.sh"]