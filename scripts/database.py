from sqlalchemy import create_engine
import pandas as pd

def upload_to_db(df):

    engine = create_engine(
        "postgresql+psycopg2://postgres:1234@127.0.0.1:5433/weather_db"
    )

    df.to_sql("weather_data", engine, if_exists="replace", index=False)

    print("Data uploaded successfully")
