from scripts.extract import extract_weather_data
from scripts.transform import transform_weather_data
from scripts.load import load_to_db
from scripts.visualize import plot_top_cities
from scripts.visualize import plot_each_city
import pandas as pd

w_cities = pd.read_csv('worldcities.csv')
w_cities = w_cities.head(40)[['city_ascii', 'lat', 'lng']]
city_ascii = w_cities['city_ascii'].to_list()
lat = w_cities['lat'].to_list()
lon = w_cities['lng'].to_list()


def main():
    print("🔹 Extracting weather data...")
    df_raw = extract_weather_data(city_ascii, lat, lon, days_back=120)

    print("🔹 Transforming data...")
    df_clean = transform_weather_data(df_raw)
    if 'datetime' in df_clean.columns:
        df_clean = df_clean.drop(columns=['datetime'])
    print(df_clean.head())  # 👈 debug print

    print("🔹 Loading data into database...")
    load_to_db(df_clean)

    print("🔹 Creating visualizations...")
    plot_top_cities(df_clean, 20, output_dir="plots")
    
    print("🔹 Creating individual plots for cities...")
    

    print("✅ Pipeline finished successfully.")
    plot_each_city(df_clean, output_dir = "plots/individual")
if __name__ == "__main__":
    main()