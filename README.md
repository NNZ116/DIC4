# AIoT 數據即時看板與模擬器

這是一個簡單的 AIoT 數據生成與可視化專案，結合了 Flask 後端資料庫寫入、Streamlit 即時數據儀表板，以及一個 HTML 前端模擬器。

## 專案結構

- `AIot.py`: Flask 伺服器與資料產生器。執行時會初始化 `aiotdb.db` SQLite 資料庫，並透過背景執行緒每 2 秒自動寫入隨機的溫度與濕度數據。同時提供 `/data` API 端點供讀取最新數據。
- `畫表.py`: Streamlit 網頁應用程式。讀取 `aiotdb.db` 的最新數據並繪製即時折線圖與顯示最新溫度。
- `HTML.html`: 前端感測器模擬器。透過 JavaScript 的 `setInterval` 每 2 秒產生隨機溫濕度數據，並發送 POST 請求到 Flask 伺服器 (附註：目前 Flask 程式碼中尚未實作 `/update_sensor` 端點，可自行擴充)。
- `aiot-數據串接與視覺化.pdf`: 專案相關說明文件。

## 環境需求

請確保已安裝以下 Python 套件：
```bash
pip install flask streamlit pandas
```

## 執行方式

1. **啟動 Flask 伺服器與資料產生器**
   開啟終端機，執行：
   ```bash
   python AIot.py
   ```
   這會啟動本地伺服器 (http://127.0.0.1:5000)，並開始自動寫入數據到資料庫。

2. **啟動 Streamlit 即時看板**
   開啟另一個終端機，執行：
   ```bash
   streamlit run 畫表.py
   ```
   瀏覽器將自動開啟看板畫面，您可以即時觀察溫濕度變化。

3. **(選用) 執行 HTML 模擬當前端點**
   直接透過瀏覽器開啟 `HTML.html` 即可看到模擬發送數據的紀錄。
