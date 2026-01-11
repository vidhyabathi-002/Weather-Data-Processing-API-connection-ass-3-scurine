from database import get_db

def get_by_date(date):
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("""
        SELECT temperature, humidity, pressure, weather_condition
        FROM weather_data WHERE date=%s
    """, (date,))
    data = cur.fetchall()
    cur.close()
    db.close()
    return data

def get_by_month(year, month):
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("""
        SELECT date, temperature, humidity, pressure, weather_condition
        FROM weather_data
        WHERE year=%s AND month=%s
    """, (year, month))
    data = cur.fetchall()
    cur.close()
    db.close()
    return data

def get_temperature_stats(year):
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("""
        SELECT month,
        MAX(temperature) AS high,
        AVG(temperature) AS median,
        MIN(temperature) AS low
        FROM weather_data
        WHERE year=%s
        GROUP BY month
    """, (year,))
    data = cur.fetchall()
    cur.close()
    db.close()
    return data
