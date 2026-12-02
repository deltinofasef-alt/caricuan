import requests
import csv
import os
import time
from datetime import datetime

# Menggunakan API publik CoinGecko (Gratis, legal, tidak perlu scraper)
API_URL = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=10&page=1&sparkline=false"
FILE_PATH = "D:/cari cuan/harga_crypto.csv"

def fetch_data():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error: {e}")
        return []

def save_to_csv(data):
    file_exists = os.path.exists(FILE_PATH)
    with open(FILE_PATH, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["name", "symbol", "current_price", "timestamp"])
        if not file_exists:
            writer.writeheader()
        for coin in data:
            writer.writerow({
                "name": coin['name'],
                "symbol": coin['symbol'],
                "current_price": coin['current_price'],
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

if __name__ == "__main__":
    data = fetch_data()
    if data:
        save_to_csv(data)
        print("Data berhasil disimpan.")
    else:
        print("Gagal ambil data.")
