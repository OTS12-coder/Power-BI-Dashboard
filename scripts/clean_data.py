import pandas as pd

def clean_data():
    df = pd.read_csv("../data/weatherAUS.csv")

    print("Before Cleaning:\n")

    print("Missing Values:")
    print(df.isnull().sum())

    print("\nDuplicates:")
    print(df.duplicated().sum())

    # add duplicates
    df = pd.concat([df, df.iloc[0:10]], ignore_index=True)

    # حذف duplicates
    df = df.drop_duplicates()

    # missing


    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        df[col] = df[col].fillna(df[col].mode()[0])


    df['Date'] = pd.to_datetime(df['Date'])
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month

    print("\nAfter Cleaning:\n")

    print("Missing Values:")
    print(df.isnull().sum())

    print("\nDuplicates:")
    print(df.duplicated().sum())


    df.to_csv("../data/cleaned_weather.csv", index=False)

    print("\nCleaned data saved successfully")

    return df


clean_data()