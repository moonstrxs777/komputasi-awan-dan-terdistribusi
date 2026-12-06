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
SOURCE_DIR="/data"
BACKUP_DIR="/backup"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# Membuat direktori sumber dan tujuan backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

# Membuat jadwal backup otomatis setiap 1 menit
cat > /etc/cron.d/backup-job <<EOF
* * * * * root rsync -av --delete "$SOURCE_DIR/" "$BACKUP_DIR/" >> "$LOG_FILE" 2>&1
EOF

# Mengatur permission file cron
chmod 0644 /etc/cron.d/backup-job

log "Jadwal backup otomatis berhasil dibuat"
log "Sumber backup: $SOURCE_DIR"
log "Tujuan backup: $BACKUP_DIR"
log "Jadwal backup: setiap 1 menit"

# Menjalankan cron dalam foreground
log "Provisioning selesai - cron mulai berjalan"
cron -f