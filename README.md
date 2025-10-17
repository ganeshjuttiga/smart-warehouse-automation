# 🚀 Smart Warehouse Automation using DevOps and IoT Simulation

## 📘 Project Overview

This project is a **Smart Warehouse Automation System** designed to demonstrate how **IoT, DevOps, and Cloud technologies** can work together to automate and monitor warehouse operations in real-time.

It simulates **sensor data generation**, processes it through a backend API, and displays live updates on an interactive **dashboard** — all running in Dockerized containers for seamless deployment and scalability.

---

## ⚙️ Key Features

✅ **Automated Sensor Simulation** – Simulates temperature, humidity, and motion data inside the warehouse.
✅ **FastAPI Backend** – Handles REST API requests for real-time sensor data.
✅ **Streamlit Dashboard** – Displays warehouse conditions dynamically in a web interface.
✅ **Dockerized Microservices** – Each component (sensor, backend, dashboard) runs as a container.
✅ **Docker Compose Integration** – Simplifies multi-service deployment with a single command.
✅ **DevOps Workflow Ready** – Can easily be extended for CI/CD pipelines, AWS hosting, and monitoring.

---

## 🧩 Tech Stack

* **Programming Language:** Python
* **Frameworks:** FastAPI, Streamlit
* **Containerization:** Docker, Docker Compose
* **Database:** SQLite (can be extended to AWS RDS or DynamoDB)
* **Cloud (Optional):** AWS EC2 for hosting
* **Version Control:** Git, GitHub

---

## 🧠 Architecture Overview

```
 ┌────────────────┐      ┌────────────────┐      ┌────────────────────┐
 │  Sensor Module │──→──│   Backend API  │──→──│  Streamlit Dashboard │
 └────────────────┘      └────────────────┘      └────────────────────┘
        ▲                        │
        │                        ▼
   Simulated IoT           JSON Data via
   data generator             FastAPI
```

---

## 🐳 Docker Setup

### **To build and run the containers:**

```bash
docker compose up --build
```

### **Services:**

| Service   | Port     | Description               |
| --------- | -------- | ------------------------- |
| Backend   | 8000     | FastAPI REST API          |
| Dashboard | 8501     | Streamlit web app         |
| Sensor    | Internal | Simulates IoT sensor data |

---

## 📊 Output Preview

* **Dashboard:** Displays real-time data such as temperature, humidity, and alerts for threshold breaches.
* **Backend:** API endpoints for fetching sensor data.
* **Logs:** Docker logs simulate real-time IoT updates.

---

## 🌐 Future Improvements

🚧 Integration with **AWS IoT Core** for live sensors.
🚧 Implement **CI/CD pipeline using GitHub Actions or Jenkins**.
🚧 Use **Prometheus + Grafana** for container monitoring.
🚧 Extend sensor simulation with ML-based anomaly detection.

---

## 👨‍💻 Author

**Ganesh Juttiga**
Aspiring DevOps Engineer | Mechanical Graduate | Cloud & Automation Enthusiast
📩 [LinkedIn](https://linkedin.com/in/ganeshjuttiga) | [GitHub](https://github.com/ganeshjuttiga)

`#DevOps` `#Docker` `#AWS` `#IoT` `#Automation` `#FastAPI` `#Streamlit` `#Python` `#SmartWarehouse`

