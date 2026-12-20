import os

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL belum diatur")

print("Konfigurasi database berhasil dibaca")

from pathlib import Path

log_path = Path("logs") / "app.log"

log_path.parent.mkdir(parents=True, exist_ok=True)

log_path.write_text(
    "Aplikasi dimulai\n",
    encoding="utf-8"
)

print("File log berhasil dibuat")
print("Lokasi:", log_path.resolve())