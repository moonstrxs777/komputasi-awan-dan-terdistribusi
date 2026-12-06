#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan
#
# Pilih SATU skenario di bawah (atau buat versi kalian sendiri, jelaskan di README.md):
#   1. Backup otomatis terjadwal
#   2. Log rotation & cleanup
#   3. Health check periodik
#
# Skeleton ini memberi kerangka umum. Isi TODO sesuai skenario pilihan kelompok.

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/opt/data"
BACKUP_DIR="/opt/backup"
BACKUP_LOG="/opt/provision/backup.log"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# TODO 1: implementasikan skenario otomasi yang kalian pilih di sini.
# Contoh skenario Backup:
#   SOURCE_DIR="/data/penting"
#   BACKUP_DIR="/data/backup"
#   mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"
#   cp -r "$SOURCE_DIR"/* "$BACKUP_DIR/backup-$(date +%Y%m%d-%H%M%S)/" 2>/dev/null || true
#   log "Backup selesai ke $BACKUP_DIR"
#
# 1. Siapkan folder sumber, tujuan, dan file log backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"
touch "$BACKUP_LOG"
log "Folder siap: $SOURCE_DIR -> $BACKUP_DIR"

# 2. Daftarkan cron: backup dengan rsync setiap 1 menit
echo "* * * * * root rsync -a --log-file=$BACKUP_LOG $SOURCE_DIR/ $BACKUP_DIR/" > /etc/cron.d/backup-job
chmod 0644 /etc/cron.d/backup-job
log "Cron terdaftar: backup setiap 1 menit"

# 3. Backup pertama langsung, supaya hasil cepat terlihat
rsync -a --log-file="$BACKUP_LOG" "$SOURCE_DIR/" "$BACKUP_DIR/"
log "Backup awal selesai"

# 4. Nyalakan cron daemon (jalan di latar belakang)
cron
log "Cron daemon berjalan"

log "Provisioning selesai"

# Jaga container tetap hidup sambil menampilkan log backup di `docker logs`
tail -f "$BACKUP_LOG"