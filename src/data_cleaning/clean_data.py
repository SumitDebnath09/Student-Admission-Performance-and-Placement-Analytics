
import pandas as pd


def load_dataset(path):
    df = pd.read_csv(path)
    return df


def remove_duplicates(df):
    return df.drop_duplicates()


def standardize_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def validate_data(df):
    return df.isnull()



import sys
import os

sys.path.insert(0, os.path.abspath("../src"))

import data_cleaning.clean_data as cd

print("File Location:", cd.__file__)
print("Available Functions:", dir(cd))



from data_cleaning.clean_data import (
    load_dataset,
    remove_duplicates,
    standardize_column_names,
    validate_data
)

print("All functions imported successfully!")
