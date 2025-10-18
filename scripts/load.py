import os
import sqlite3
from sqlalchemy import create_engine





def load_to_db(df, db_path='database/weather.db'):
    # Make sure the folder exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    # Create a raw SQLite connection (safe for Pandas)
    conn = sqlite3.connect(db_path)
    df.to_sql('daily_weather', conn, if_exists='replace', index=False)
    conn.close()

    print(f"✅ {len(df)} rows written to {db_path}")
