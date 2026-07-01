import psutil
import sqlite3
import datetime
import time


# 1. Database Ayarları
def init_db():
    conn = sqlite3.connect('system_logs.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS usage_logs
                      (
                          timestamp
                          TEXT,
                          cpu
                          REAL,
                          ram
                          REAL
                      )''')
    conn.commit()
    conn.close()


# 2. Veri Çekme ve Kaydetme
def log_resources():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Log dosyasına yaz
    with open("system_activity.log", "a") as f:
        f.write(f"{timestamp} - CPU: {cpu}% | RAM: {ram}%\n")

    # Veritabanına yaz
    conn = sqlite3.connect('system_logs.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usage_logs VALUES (?, ?, ?)", (timestamp, cpu, ram))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Monitoring started...")
    while True:
        log_resources()
        time.sleep(5)