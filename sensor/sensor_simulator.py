import requests
import random
import time
from datetime import datetime

BACKEND_URL = "http://backend:8000/data"

def send_data():
    while True:
        data = {
            "temperature": round(random.uniform(18, 35), 2),
            "humidity": round(random.uniform(40, 75), 2),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        try:
            response = requests.post(BACKEND_URL, json=data)
            print(f"Sent: {data} | Response: {response.status_code}")
        except Exception as e:
            print("Error sending data:", e)
        time.sleep(5)

if __name__ == "__main__":
    send_data()

