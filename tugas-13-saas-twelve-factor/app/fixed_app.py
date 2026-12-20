
"""
Tugas 13 - Perbaikan Aplikasi berdasarkan Twelve-Factor App
Fokus: Factor II (Dependencies) dan Factor III (Config)
"""

import os
import logging
from pathlib import Path

import requests


# ==================================================
# 1. CONFIGURATION (FACTOR III)
# ==================================================

DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")
PAYMENT_API_URL = os.getenv("PAYMENT_API_URL")
LOG_PATH = os.getenv("LOG_PATH", "logs/app.log")


# ==================================================
# 2. VALIDATION CONFIGURATION
# ==================================================

required_configs = {
    "DATABASE_URL": DATABASE_URL,
    "PAYMENT_API_KEY": PAYMENT_API_KEY,
    "PAYMENT_API_URL": PAYMENT_API_URL,
}

missing_configs = [
    name for name, value in required_configs.items()
    if not value
]

if missing_configs:
    raise ValueError(
        "Konfigurasi berikut belum diatur: "
        + ", ".join(missing_configs)
    )


# ==================================================
# 3. PORTABLE LOG PATH
# ==================================================

log_path = Path(LOG_PATH).expanduser()

# Jika path relatif, gunakan direktori aplikasi sebagai dasar.
if not log_path.is_absolute():
    log_path = Path(__file__).resolve().parent / log_path

# Membuat direktori log jika belum tersedia.
log_path.parent.mkdir(parents=True, exist_ok=True)


# ==================================================
# 4. LOGGING CONFIGURATION
# ==================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(log_path, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# ==================================================
# 5. PAYMENT NOTIFICATION
# ==================================================

def kirim_notifikasi_pembayaran(user_id, jumlah):
    """
    Mengirim notifikasi pembayaran ke payment gateway.
    """

    try:
        response = requests.post(
            PAYMENT_API_URL,
            headers={
                "Authorization": f"Bearer {PAYMENT_API_KEY}"
            },
            json={
                "user_id": user_id,
                "jumlah": jumlah
            },
            timeout=10
        )

        response.raise_for_status()

        logger.info(
            "Notifikasi pembayaran berhasil dikirim untuk user_id=%s",
            user_id
        )

        return response.status_code

    except requests.exceptions.RequestException:
        logger.exception(
            "Gagal mengirim notifikasi pembayaran untuk user_id=%s",
            user_id
        )

        return None


# ==================================================
# 6. MAIN PROGRAM
# ==================================================

if __name__ == "__main__":

    logger.info("Aplikasi dimulai.")

    # DATABASE_URL telah dibaca dan divalidasi.
    # Koneksi database belum dilakukan karena
    # studi kasus tidak menyediakan implementasi koneksi DB.

    logger.info("Konfigurasi database berhasil dibaca.")
    logger.info("Lokasi log: %s", log_path)

    logger.info("Aplikasi siap menjalankan fungsi pembayaran.")
