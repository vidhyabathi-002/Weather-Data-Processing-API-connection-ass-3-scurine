# Delhi Weather API 🌤️

**Project:** Weather Data Processing & API System (Assignment 3)

A small FastAPI-based service that loads a CSV weather dataset into a MySQL database and exposes simple endpoints to query weather by date, by month, and monthly temperature statistics.

---

## 🔧 Features

- Loads `data/testset.csv` into a MySQL table (`weather_data`) using `loader.py` ✅
- REST API built with **FastAPI** (`api.py`) with three endpoints:
  - `GET /weather/date/{date}` — returns weather readings for the given exact datetime
  - `GET /weather/month/{year}/{month}` — returns all readings for the given month
  - `GET /temperature/{year}` — returns monthly temperature stats (max, avg, min)
- Simple service layer in `services.py` for DB queries

---

## ⚙️ Prerequisites

- Python 3.8+ installed
- MySQL server running (or compatible MySQL instance)
- Basic familiarity with Python virtual environments

---

## 📦 Installation

1. (Optional) Create and activate a virtualenv:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# PowerShell
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```bash
pip install fastapi uvicorn pandas numpy mysql-connector-python
# Or, if you use a requirements file:
# pip install -r requirements.txt
```

---

## 🛠️ Database setup

The project expects a MySQL database named `weather_db` (defaults set in `database.py`). Update `database.py` if you need different credentials.

Create the database and the `weather_data` table before loading data. Example SQL:

```sql
CREATE DATABASE weather_db;
USE weather_db;

CREATE TABLE weather_data (
  id INT AUTO_INCREMENT PRIMARY KEY,
  date DATETIME,
  year INT,
  month INT,
  day INT,
  temperature FLOAT,
  humidity FLOAT,
  pressure FLOAT,
  heat_index FLOAT,
  weather_condition VARCHAR(255)
);
```

If your MySQL user/password are not `root`/`root`, edit `database.py`.

---

## 🔁 Load the dataset

To import `data/testset.csv` into the database, run:

```bash
python loader.py
```

This script will:
- read `data/testset.csv`
- normalize column names
- coerce dates and drop invalid rows
- insert rows into `weather_data`

You should see `Weather data successfully loaded into MySQL` when finished.

---

## 🚀 Run the API

Start the server with:

```bash
python main.py
```

The app runs by default on `http://127.0.0.1:8000` and exposes the FastAPI interactive docs at `http://127.0.0.1:8000/docs`.

---

## 📡 Example requests

- Get weather on a specific date (exact match):

```bash
curl "http://127.0.0.1:8000/weather/date/2020-01-01 00:00:00"
```

- Get all readings for March 2020:

```bash
curl "http://127.0.0.1:8000/weather/month/2020/3"
```

- Get monthly temperature stats for 2020:

```bash
curl "http://127.0.0.1:8000/temperature/2020"
```

Response formats are JSON arrays/objects as returned by the DB queries in `services.py`.

> Note: The `date` endpoint uses exact equality on the `date` column; you may need to pass the full datetime string matching exactly an inserted row.

---

## 🧪 Testing & Troubleshooting

- If you get a DB connection error, confirm MySQL is running and credentials in `database.py` are correct.
- If `loader.py` inserts nothing, check that `data/testset.csv` exists and contains valid `datetime_utc` values.
- For fast iteration use the Swagger UI at `/docs` to try endpoints.

---

## 🧩 Contributing

1. Fork the repo
2. Add tests if you change behavior
3. Open a PR with a clear description

---

## 📄 License

This project is provided as-is for educational purposes.

---

If you'd like, I can also:
- add a `requirements.txt`
- add a small script to create the DB schema automatically
- add example unit tests for the service layer

Happy to make those changes next! ✅