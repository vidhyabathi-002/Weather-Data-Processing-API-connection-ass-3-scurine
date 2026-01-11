import pandas as pd
from database import get_db
import numpy as np

# Load CSV
df = pd.read_csv("data/testset.csv")

# Rename columns
df = df.rename(columns={
    "datetime_utc": "date",
    " _conds": "weather_condition",
    " _tempm": "temperature",
    " _hum": "humidity",
    " _pressurem": "pressure",
    " _heatindexm": "heat_index"
})

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove rows with invalid date
df = df.dropna(subset=["date"])

# Fill missing values with NULL-compatible values
df["weather_condition"] = df["weather_condition"].fillna("Unknown")
df["temperature"] = df["temperature"].fillna(0)
df["humidity"] = df["humidity"].fillna(0)
df["pressure"] = df["pressure"].fillna(0)
df["heat_index"] = df["heat_index"].fillna(0)

# Extract year, month, day
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day

# Keep required columns
df = df[[
    "date", "year", "month", "day",
    "temperature", "humidity", "pressure",
    "heat_index", "weather_condition"
]]

# Convert pandas NaN → Python None
df = df.replace({np.nan: None})

# Connect to MySQL
db = get_db()
cursor = db.cursor()

# Insert safely
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO weather_data
        (date, year, month, day, temperature, humidity, pressure, heat_index, weather_condition)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, tuple(row))

db.commit()
cursor.close()
db.close()

print("Weather data successfully loaded into MySQL")
