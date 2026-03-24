import streamlit as st
import sqlite3
import pandas as pd
import time

st.title("📊 AIoT 數據即時看板")
placeholder = st.empty()

while True:
    conn = sqlite3.connect('aiotdb.db')
    df = pd.read_sql_query("SELECT * FROM sensors ORDER BY timestamp DESC LIMIT 30", conn)
    conn.close()

    if not df.empty:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        with placeholder.container():
            st.metric("最新溫度", f"{df['temperature'].iloc[0]} °C")
            st.line_chart(df.set_index('timestamp')[['temperature', 'humidity']])
    
    time.sleep(2)