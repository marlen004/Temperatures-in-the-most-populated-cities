import pandas as pd
import requests
from datetime import date, timedelta

def extract_weather_data(city_ascii, lat, lon, days_back = 120):
    if len(city_ascii) != len(lat) or len(lat) != len(lon):
        raise ValueError("Lengths of city_ascii, lat, and lon must be equal")
    end_date = date.today()
    start_date = end_date - timedelta(days=days_back)
    data = {}
    n = len(city_ascii)
    for city, la, lo in zip(city_ascii, lat, lon):
        url = (
            f"https://archive-api.open-meteo.com/v1/archive?"
            f"latitude={la}&longitude={lo}"
            f"&start_date={start_date}&end_date={end_date}"
            f"&hourly=temperature_2m"
        )
        try:
            response = requests.get(url)
            response.raise_for_status()
            response_json = response.json()
        except requests.RequestException as e:
            print(f"Failed to fetch {city}: {e}")
            continue
        times = pd.to_datetime(response_json['hourly']['time'])
        temperatures = response_json['hourly']['temperature_2m']
        data[city] = pd.Series(temperatures, index = times)
        
        
    df = pd.DataFrame(data)
    return df