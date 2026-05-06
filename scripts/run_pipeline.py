from clean_data import clean_data
from database import upload_to_db
import datetime

def run_pipeline():
    print("Cleaning data...")
    df = clean_data()

    print("Uploading to database...")
    upload_to_db(df)
    print("Run time:", datetime.datetime.now())

    print("Done!")

if __name__ == "__main__":
    run_pipeline()