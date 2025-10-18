import matplotlib.pyplot as plt
import os
import pandas as pd

import matplotlib.pyplot as plt
import os

import matplotlib.pyplot as plt
import os
import pandas as pd

def plot_top_cities(df_daily, top_n=10, output_dir="plots"):
    # Ensure datetime index
    if not isinstance(df_daily.index, pd.DatetimeIndex):
        df_daily.index = pd.to_datetime(df_daily.index)

    # Convert to numeric and drop invalid columns
    df_daily = df_daily.apply(pd.to_numeric, errors='coerce')
    df_daily = df_daily.dropna(axis=1, how='all')  # drop columns that are all NaN

    if df_daily.empty:
        raise ValueError("No valid temperature data available for plotting.")

    # Select top N cities by mean temperature
    mean_temps = df_daily.mean().sort_values(ascending=False)
    top_cities = mean_temps.head(top_n).index
    df_top = df_daily[top_cities]

    # Plot setup
    plt.figure(figsize=(14, 7))
    for city in df_top.columns:
        plt.plot(df_top.index, df_top[city], label=city, linewidth=2)

    plt.xlabel("Date")
    plt.ylabel("Average Daily Temperature (°C)")
    plt.title(f"Top {top_n} Warmest Cities — Daily Average Temperature")
    plt.legend(fontsize=8, loc="upper left", ncol=2)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    # Save output
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "daily_avg_top_cities.png")
    plt.savefig(path)
    plt.close()
    print(f"✅ Plot saved to {path}")

def plot_each_city(df_daily, output_dir="plots/individual"):
    # Ensure datetime index
    if not isinstance(df_daily.index, pd.DatetimeIndex):
        df_daily.index = pd.to_datetime(df_daily.index)

    # Convert to numeric and drop invalid columns
    df_daily = df_daily.apply(pd.to_numeric, errors='coerce')
    df_daily = df_daily.dropna(axis=1, how='all')  # drop columns that are all NaN

    if df_daily.empty:
        raise ValueError("No valid temperature data available for plotting.")

    # Prepare output directory
    os.makedirs(output_dir, exist_ok=True)

    # Generate and save individual plots
    for city in df_daily.columns:
        city_data = df_daily[city].dropna()

        if city_data.empty:
            continue  # skip cities without valid data

        plt.figure(figsize=(10, 5))
        plt.plot(city_data.index, city_data.values, color="tab:blue", linewidth=2)
        plt.title(f"Average Daily Temperature — {city}")
        plt.xlabel("Date")
        plt.ylabel("Temperature (°C)")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()

        # Sanitize filename (in case of special characters)
        safe_city_name = "".join(c for c in city if c.isalnum() or c in (" ", "_", "-")).rstrip()
        filepath = os.path.join(output_dir, f"{safe_city_name}.png")

        plt.savefig(filepath)
        plt.close()

    print(f"✅ Individual plots saved to: {output_dir}")
