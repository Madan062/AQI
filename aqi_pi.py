from flask import Flask, request, jsonify
import mysql.connector

# ✅ Flask app setup
app = Flask(__name__)

# --- MySQL Configuration ---
DB_CONFIG = {
    "host": "localhost",
    "user": "root",         # ⚠ Replace with your MySQL username
    "password": "root",         # ⚠ Replace with your MySQL password
    "database": "aqi_db"
}

# --- Initialize Database ---
def init_db():
    conn = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    c = conn.cursor()
    c.execute("CREATE DATABASE IF NOT EXISTS aqi_db")
    conn.commit()
    conn.close()

    conn = mysql.connector.connect(**DB_CONFIG)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS aqi_data (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    temperature FLOAT,
                    humidity FLOAT,
                    mq135 FLOAT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )''')
    conn.commit()
    conn.close()

# --- Route to receive data from ESP32 ---
@app.route('/add_data', methods=['POST'])
def add_data():
    data = request.get_json()
    temperature = data.get('temperature')
    humidity = data.get('humidity')
    mq135 = data.get('mq135')

    conn = mysql.connector.connect(**DB_CONFIG)
    c = conn.cursor()
    c.execute(
        "INSERT INTO aqi_data (temperature, humidity, mq135) VALUES (%s, %s, %s)",
        (temperature, humidity, mq135)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Data inserted successfully"}), 200

# --- Route to fetch all data ---
@app.route('/get_data', methods=['GET'])
def get_data():
    conn = mysql.connector.connect(**DB_CONFIG)
    c = conn.cursor()
    c.execute("SELECT * FROM aqi_data ORDER BY timestamp DESC LIMIT 10")
    rows = c.fetchall()
    conn.close()

    data_list = []
    for row in rows:
        data_list.append({
            "id": row[0],
            "temperature": row[1],
            "humidity": row[2],
            "mq135": row[3],
            "timestamp": row[4].strftime("%Y-%m-%d %H:%M:%S")
        })

    return jsonify(data_list)

# --- Main execution ---
if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)