from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

class SensorData(BaseModel):
    temperature: float
    humidity: float
    timestamp: str

# Initialize DB
conn = sqlite3.connect('sensor_data.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    temperature REAL,
                    humidity REAL,
                    timestamp TEXT)''')
conn.commit()

@app.post("/data")
def receive_data(data: SensorData):
    cursor.execute("INSERT INTO data (temperature, humidity, timestamp) VALUES (?, ?, ?)",
                   (data.temperature, data.humidity, data.timestamp))
    conn.commit()
    return {"message": "Data received successfully"}

@app.get("/latest")
def get_latest_data():
    cursor.execute("SELECT temperature, humidity, timestamp FROM data ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()
    if row:
        return {"temperature": row[0], "humidity": row[1], "timestamp": row[2]}
    else:
        return {"message": "No data found"}

