import pandas as pd
import numpy as np
import os

def load_dataset(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        print("Error: File not found:")
        
def standardize_column_names(df):
    df.columns = df.columns.str.strip()  #remove extra spaces
    df.columns = df.columns.str.lower()  #lowercase
    df.columns = df.columns.str.replace(" ", "_")  #spaces to underscores
    return df

def standardize_categorical_values(df, allowed_values):
    for column in df.select_dtypes(include="str").columns:  #text columns
        df[column] = df[column].str.strip()  #remove extra spaces

    for column, values in allowed_values.items():
        for value in values:  #fix capital letters
            df.loc[df[column].str.lower() == value.lower(), column] = value
    return df

def remove_duplicates(df):
    df = df.drop_duplicates()  #remove exact copies
    return df

def handle_missing_values(df, fill_values):
    for column, value in fill_values.items():
        df[column] = df[column].fillna(value)
    return df

def convert_data_types(df, date_columns, number_columns, category_columns):
    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")
    for column in number_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    for column in category_columns:
        df[column] = df[column].astype("category")
    return df

def validate_data(name, checks):
    results = []
    for check, bad_rows in checks.items():
        count = bad_rows.sum()  #number of invalid rows
        results.append({"dataset": name, "check": check, "invalid_records": count})
    return pd.DataFrame(results)

def save_cleaned_dataset(df, name):
    os.makedirs("../data/processed", exist_ok=True)  #creating output directory
    output_file = f"../data/processed/{name}.csv"
    df.to_csv(output_file, index=False)
    print("Saved:", output_file)