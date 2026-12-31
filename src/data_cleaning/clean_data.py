import pandas as pd
from pathlib import Path

datasets = {
    'admissions': '../data/raw/admissions.csv',
    'attendance': '../data/raw/attendance.csv',
    'fees': '../data/raw/fees.csv',
    'performance': '../data/raw/performance.csv',
    'placement': '../data/raw/placement.csv',
    'students': '../data/raw/students.csv'
}

def load_dataset(path):
    """
    Load a CSV dataset and return a DataFrame.
    """
    df = pd.read_csv(path)
    print(f"Dataset loaded successfully: {path}")

    return df


def standardize_column_names(df):
    """
    Remove unnecessary spaces, convert column names
    to uppercase, and replace spaces with underscores.
    """

    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .tolist()
    )

    return df


def convert_data_types(df):
    """
    Convert appropriate date columns into datetime.
    """

    df = df.copy()
    for col in df.columns:
        if "date" in col:
            df[col] = pd.to_datetime(
                df[col],
                errors="coerce",
                format="mixed"
            )

    return df


def standardize_categorical_values(df):
    """
    Remove leading/trailing spaces and extra spaces
    from categorical/text columns.
    """

    df = df.copy()

    categorical_columns = df.select_dtypes(
        include=["object", "string", "category"]
    ).columns

    for col in categorical_columns:
        df[col] = (
            df[col]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
            .str.lower()
        )
    
    return df

def remove_duplicates(df):
    """
    Remove exact duplicate records and return
    the cleaned DataFrame and duplicate count.
    """
    df = df.copy()

    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates().reset_index(drop=True)
    
    return df, duplicate_count

def handle_missing_values(df):
    """
    Handle missing values based on column data types.

    Date columns      -> Forward fill
    Numerical columns -> Median
    Categorical       -> Mode
    """

    df = df.copy()

    # Capture missing values before imputation
    missing_summary = df.isnull().sum()

    for col in df.columns:
        # Date columns
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].ffill()

        # Numerical columns
        elif pd.api.types.is_numeric_dtype(df[col]):
            if df[col].notna().any():
                df[col] = df[col].fillna(df[col].median())

        # Categorical columns
        else:
            if df[col].notna().any():
                mode_value = df[col].mode()
                if not mode_value.empty:
                    df[col] = df[col].fillna(mode_value[0])

    return df, missing_summary


def validate_data(df):
    """
    Validate the cleaned dataset and generate
    a data-quality summary.
    """
    validation_report = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "duplicate_rows": int(
            df.duplicated().sum()
        ),
        "total_missing_values": int(
            df.isnull().sum().sum()
        ),
        "missing_values_by_column": (
            df.isnull().sum()
        ),
        "data_types": df.dtypes
    }

    print("\n========== DATA VALIDATION ==========")
    print("Total Rows:", validation_report["total_rows"])
    print("Total Columns:", validation_report["total_columns"])
    print("Duplicate Rows:", validation_report["duplicate_rows"])
    print(
        "Total Missing Values:",
        validation_report["total_missing_values"]
    )
    print("\nMissing Values By Column:")
    print(validation_report["missing_values_by_column"])
    print("\nData Types:")
    print(validation_report["data_types"])

    return validation_report


def save_cleaned_dataset(df, name, output_dir=None):

    output_dir = Path(output_dir) if output_dir else (
        Path.cwd().parent / "data" / "processed"
    )

    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / f"{name}_cleaned.csv"

    df.to_csv(output_path, index=False)

    print(f"Dataset saved: {output_path}")

    return output_path


# --------------------------------------------------
# MAIN REUSABLE CLEANING FUNCTION
# --------------------------------------------------

def clean_dataset(name, path, output_dir=None):
    """
    Execute the complete dataset-cleaning pipeline.
    """

    # 1. Load dataset
    df = load_dataset(path)

    original_rows = len(df)

    # 2. Standardize column names
    df = standardize_column_names(df)

    # 3. Convert data types
    df = convert_data_types(df)

    # 4. Standardize categorical values
    df = standardize_categorical_values(df)

    # 5. Remove duplicates
    df, duplicate_count = remove_duplicates(df)

    # 6. Handle missing values
    df, missing_summary = handle_missing_values(df)

    # 7. Validate cleaned dataset
    validation_report = validate_data(df)

    # 8. Save cleaned dataset
    output_path = save_cleaned_dataset(
        df,
        name,
        output_dir
    )

    # 9. Cleaning summary
    print("\n========== CLEANING SUMMARY ==========")

    print("Dataset:", name)

    print("Original Rows:", original_rows)

    print("Final Rows:", len(df))

    print("Duplicates Removed:", duplicate_count)

    print(
        "Missing Values Before Cleaning:",
        missing_summary.sum()
    )

    print(
        "Missing Values After Cleaning:",
        df.isnull().sum().sum()
    )

    print("Output File:", output_path)

    return df
