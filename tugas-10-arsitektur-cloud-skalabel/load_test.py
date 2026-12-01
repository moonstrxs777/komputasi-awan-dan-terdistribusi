
"""
Tugas 10 - Load Test Sederhana

Mengirim request konkuren ke Load Balancer
dan menghitung distribusi request setiap instance.
"""

import urllib.request
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = 300
CONCURRENCY = 30

hasil = Counter()
latencies = []


def kirim_request():
    start = time.perf_counter()

    try:
        with urllib.request.urlopen(TARGET_URL, timeout=10) as resp:
            body = resp.read().decode("utf-8")

            # Ekstrak ID instance dari response body
            # Format: Ditangani oleh instance: app1
            instance_id = body.split(":", 1)[1].strip()

            if not instance_id:
                raise ValueError("Instance ID tidak ditemukan")

            latency = time.perf_counter() - start

            return instance_id, latency

    except Exception:
        latency = time.perf_counter() - start
        return "ERROR", latency


def main():
    print(
        f"Mengirim {TOTAL_REQUESTS} request "
        f"dengan concurrency {CONCURRENCY} ..."
    )

    start = time.perf_counter()

    # Membatasi thread aktif maksimal 30
    with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:

        futures = [
            executor.submit(kirim_request)
            for _ in range(TOTAL_REQUESTS)
        ]

        for future in as_completed(futures):
            instance_id, latency = future.result()

            hasil[instance_id] += 1
            latencies.append(latency)

    durasi = time.perf_counter() - start

    total_error = hasil.get("ERROR", 0)
    total_sukses = TOTAL_REQUESTS - total_error

    print(f"\nSelesai dalam {durasi:.2f} detik")
    print("\nDistribusi beban per instance:")

    for instance_id, jumlah in hasil.most_common():
        print(f"  {instance_id}: {jumlah} request")

    print("\nStatistik pengujian:")
    print(f"Total request  : {TOTAL_REQUESTS}")
    print(f"Berhasil       : {total_sukses}")
    print(f"Gagal          : {total_error}")
    print(f"Concurrency    : {CONCURRENCY}")

    if latencies:
        sorted_latency = sorted(latencies)
        avg_latency = sum(latencies) / len(latencies)
        p95_index = int(0.95 * (len(sorted_latency) - 1))
        p95_latency = sorted_latency[p95_index]

        print(f"Rata-rata latency : {avg_latency * 1000:.2f} ms")
        print(f"P95 latency       : {p95_latency * 1000:.2f} ms")
        print(f"Throughput        : {total_sukses / durasi:.2f} request/detik")


if __name__ == "__main__":
    main()
