from flask import Flask, jsonify
import pandas as pd
import os

app = Flask(__name__)
DATA_FILE = "D:/cari cuan/harga_crypto.csv"

@app.route('/api/data', methods=['GET'])
def get_data():
    if not os.path.exists(DATA_FILE):
        return jsonify({"error": "Data belum tersedia"}), 404
    
    # Baca data terakhir
    df = pd.read_csv(DATA_FILE)
    return jsonify(df.tail(10).to_dict(orient='records'))

if __name__ == '__main__':
    # Flask untuk akses lokal. Untuk jual ke luar, harus di-deploy ke Cloud (Heroku/Render/VPS)
    app.run(port=5000)
