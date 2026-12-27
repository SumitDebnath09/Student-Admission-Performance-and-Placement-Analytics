import pandas as pd
import os

def load_dataset(path):
    return pd.read_csv(path)

def handle_missing_values(df):
    return df

def remove_duplicates(df):
    return df.drop_duplicates()

def standardize_column_names(df):
    df.columns = (df.columns.str.strip().str.lower()
                  .str.replace(" ", "_"))
    return df

def convert_data_types(df):
    for col in df.columns:
        if "date" in col:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

def standardize_categorical_values(df):
    for col in df.select_dtypes("object"):
        df[col] = df[col].str.strip()
    return df

def validate_data(df):
    return df.isnull().sum()

def save_cleaned_dataset(df, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)