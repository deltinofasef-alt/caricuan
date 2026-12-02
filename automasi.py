import time
import subprocess
import os

# Menjalankan script setiap 60 detik (bisa diubah sesuai kebutuhan)
# Cron job atau Windows Task Scheduler lebih baik, tapi ini versi lazy senior dev
script_path = "D:/cari cuan/crypto_tracker.py"
python_exec = "C:/Users/MyBook Z Series/AppData/Local/Python/bin/python.exe"

print("Automasi berjalan. Tekan Ctrl+C untuk berhenti.")
try:
    while True:
        subprocess.run([python_exec, script_path])
        time.sleep(60)
except KeyboardInterrupt:
    print("Automasi dihentikan.")
