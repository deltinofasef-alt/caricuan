import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime
import os

TARGET_URL = "https://www.tokopedia.com/search?q=vga+rtx"

def scrape_vga():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    print(f"Mengambil data dari {TARGET_URL}...")
    try:
        response = requests.get(TARGET_URL, headers=headers, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"Error: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    results = []
    
    # Selector Priceza (berubah-ubah, perbaiki jika perlu dengan inspect elemen)
    items = soup.select('.item-info') 
    for item in items:
        name = item.select_one('.item-name')
        price = item.select_one('.item-price')
        if name and price:
            results.append({
                "produk": name.get_text(strip=True),
                "harga": price.get_text(strip=True),
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
    return results

def save_data(data):
    filepath = "D:/cari cuan/harga_vga.csv"
    file_exists = os.path.exists(filepath)
    with open(filepath, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["produk", "harga", "timestamp"])
        if not file_exists:
            writer.writeheader()
        writer.writerows(data)
    print(f"Berhasil simpan {len(data)} item ke {filepath}")

if __name__ == "__main__":
    data = scrape_vga()
    if data:
        save_data(data)
    else:
        print("Data kosong. Periksa selector CSS.")

