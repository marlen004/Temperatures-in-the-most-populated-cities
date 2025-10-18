import pandas as pd

def transform_weather_data(df):

    # Reset index to make datetime a column
    
    df = df.reset_index().rename(columns={'index': 'datetime'})
    
    # Convert datetime column
    
    df['datetime'] = pd.to_datetime(df['datetime'])
    df['date'] = df['datetime'].dt.date
    
    # Melt wide DataFrame to long format
    
    daily_avg = df.groupby('date').mean()
    
    return daily_avg