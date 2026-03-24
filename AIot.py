import sqlite3
import random
import time
import threading
from flask import Flask, request, jsonify

app = Flask(__name__)
DB_NAME = 'aiotdb.db'

# --- 步驟 1: 初始化資料庫 (每次執行先清空) ---
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 新增這兩行：如果資料表存在就刪除，達到清空效果
    print("正在清空舊的資料庫數據...")
    cursor.execute('DROP TABLE IF EXISTS sensors')
    
    # 重新建立資料表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            temperature REAL,
            humidity REAL
        )
    ''')
    conn.commit()
    conn.close()
    print(f"資料庫 {DB_NAME} 已重置並就緒。")

# --- 步驟 2: 自動產生數據 (每 2 秒寫入一次) ---
def auto_generate_data():
    while True:
        temp = round(random.uniform(20.0, 35.0), 2)
        hum = round(random.uniform(40.0, 80.0), 2)
        try:
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO sensors (temperature, humidity) VALUES (?, ?)", (temp, hum))
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"寫入錯誤: {e}")
        time.sleep(2)

@app.route('/data', methods=['GET'])
def get_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sensors ORDER BY timestamp DESC LIMIT 10")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    init_db() # 執行時會先呼叫這裡來清空並重建
    
    data_thread = threading.Thread(target=auto_generate_data, daemon=True)
    data_thread.start()
    
    print("啟動 Flask 伺服器...")
    app.run(port=5000)