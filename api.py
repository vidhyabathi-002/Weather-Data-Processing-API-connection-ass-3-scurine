from fastapi import FastAPI
from services import *

app = FastAPI(title="Delhi Weather API")

@app.get("/weather/date/{date}")
def weather_by_date(date: str):
    return get_by_date(date)

@app.get("/weather/month/{year}/{month}")
def weather_by_month(year: int, month: int):
    return get_by_month(year, month)

@app.get("/temperature/{year}")
def temperature_stats(year: int):
    return get_temperature_stats(year)
