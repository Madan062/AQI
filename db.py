import sqlite3
from datetime import datetime

# ✅ SQLite Database file name
DB_FILE = "aqi_data.db"

# ✅ Initialize DB and Table
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS sensordata (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp TEXT,
                        mq135 REAL,
                        temperature REAL,
                        humidity REAL
                    )''')
    conn.commit()
    conn.close()

# ✅ Insert Data
def insert_data(mq135, temperature, humidity):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO sensordata (timestamp, mq135, temperature, humidity) VALUES (?, ?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), mq135, temperature, humidity)
    )
    conn.commit()
    conn.close()

# ✅ Fetch last entry
def get_latest():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sensordata ORDER BY id DESC LIMIT 1")
    rows = cursor.fetchall()
    conn.close()
    return rows

# ✅ Fetch all entries
def get_all():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sensordata ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()
    return rows
