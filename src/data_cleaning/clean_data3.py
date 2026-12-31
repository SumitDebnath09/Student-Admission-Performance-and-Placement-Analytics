import os
import pandas as pd

# ==================================================
# 1. PROJECT DIRECTORY CONFIGURATION
# ==================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed2"
)

REPORT_DIR = os.path.join(
    BASE_DIR, "reports"
)

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)


# ==================================================
# 2. LOAD DATASET
# ==================================================

def load_dataset(path):

    df = pd.read_csv(path)

    print(f"Dataset loaded successfully: {path}")

    return df


# ==================================================
# 3. STANDARDIZE COLUMN NAMES
# ==================================================

def standardize_column_names(df):

    df = df.copy()

    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

    if df.columns.duplicated().any():
        raise ValueError(
            "Duplicate column names found after standardization."
        )

    return df


# ==================================================
# 4. CONVERT DATA TYPES
# ==================================================

def convert_data_types(df):

    df = df.copy()

    invalid_records = 0

    for col in df.columns:

        if "date" in col:

            before_conversion = df[col].copy()

            df[col] = pd.to_datetime(
                df[col],
                errors="coerce",
                format="mixed"
            )

            invalid_records += int(
                (
                    before_conversion.notna()
                    & df[col].isna()
                ).sum()
            )

    return df, invalid_records


# ==================================================
# 5. STANDARDIZE CATEGORICAL VALUES
# ==================================================

def standardize_categorical_values(df):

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

# ==================================================
# 6. REMOVE DUPLICATES
# ==================================================

def remove_duplicates(df):

    df = df.copy()

    duplicate_count = int(df.duplicated().sum())

    df = (
        df.drop_duplicates()
        .reset_index(drop=True)
    )

    return df, duplicate_count

# ==================================================
# 7. HANDLE MISSING VALUES
# ==================================================

def handle_missing_values(df):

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

                df[col] = df[col].fillna(
                    df[col].median()
                )

        # Categorical columns
        else:

            if df[col].notna().any():

                mode_value = df[col].mode()

                if not mode_value.empty:

                    df[col] = df[col].fillna(
                        mode_value[0]
                    )

    return df, missing_summary

# ==================================================
# 8. VALIDATE DATASET
# ==================================================

def validate_data(df):

    validation_report = {

        "total_rows": len(df),

        "total_columns": len(df.columns),

        "duplicate_rows": int(
            df.duplicated().sum()
        ),

        "total_missing_values": int(
            df.isnull().sum().sum()
        ),

        "missing_values_by_column": df.isnull().sum(),

        "data_types": df.dtypes

    }

    print("\n========== DATA VALIDATION ==========")

    print(
        "Total Rows:",
        validation_report["total_rows"]
    )

    print(
        "Total Columns:",
        validation_report["total_columns"]
    )

    print(
        "Duplicate Rows:",
        validation_report["duplicate_rows"]
    )

    print(
        "Total Missing Values:",
        validation_report["total_missing_values"]
    )

    print("\nMissing Values By Column:")

    print(
        validation_report["missing_values_by_column"]
    )

    print("\nData Types:")

    print(
        validation_report["data_types"]
    )

    return validation_report


# ==================================================
# 9. SAVE CLEANED DATASET
# ==================================================

def save_cleaned_dataset(df, name, output_dir=None):

    output_dir = output_dir or PROCESSED_DIR

    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(
        output_dir,
        f"{name}_cleaned.csv"
    )

    df.to_csv(
        output_path,
        index=False
    )

    print(f"Dataset saved: {output_path}")

    return output_path


# ==================================================
# 10. COMPLETE DATASET CLEANING FUNCTION
# ==================================================

def clean_dataset(name, path, output_dir=None):

    # 1. Load dataset
    df = load_dataset(path)

    original_rows = len(df)

    # 2. Standardize column names
    df = standardize_column_names(df)

    # Capture original data types
    original_dtypes = (
        df.dtypes.astype(str).to_dict()
    )

    # 3. Convert data types
    df, invalid_records = convert_data_types(df)

    # 4. Standardize categorical values
    df = standardize_categorical_values(df)

    # 5. Remove duplicates
    df, duplicate_count = remove_duplicates(df)

    # 6. Handle missing values
    df, missing_summary = handle_missing_values(df)

    missing_after = df.isnull().sum()

    # 7. Validate cleaned dataset
    validation_report = validate_data(df)

    # 8. Save cleaned dataset
    output_path = save_cleaned_dataset(
        df,
        name,
        output_dir
    )

    # 9. Cleaning metrics
    metrics = {

        "original_records": original_rows,

        "cleaned_records": len(df),

        "duplicates_removed": duplicate_count,

        "missing_before": int(
            missing_summary.sum()
        ),

        "missing_after": int(
            missing_after.sum()
        ),

        "missing_handled": int(
            (missing_summary - missing_after)
            .clip(lower=0)
            .sum()
        ),

        "invalid_date_values": invalid_records

    }

    print("\n========== CLEANING SUMMARY ==========")

    print("Dataset:", name)

    print("Original Rows:", original_rows)

    print("Final Rows:", len(df))

    print("Duplicates Removed:", duplicate_count)

    print(
        "Missing Values Before:",
        metrics["missing_before"]
    )

    print(
        "Missing Values After:",
        metrics["missing_after"]
    )

    print(
        "Invalid Date Values:",
        invalid_records
    )

    print("Output File:", output_path)

    return (
        df,
        metrics,
        original_dtypes,
        missing_summary
    )


# ==================================================
# 11. GENERATE ALL DATA QUALITY REPORTS
# ==================================================

def generate_data_quality_reports(
    cleaned_datasets,
    cleaning_details
):

    missing_reports = []

    duplicate_reports = []

    dtype_reports = []

    quality_reports = []

    integration_reports = []

    for name, df in cleaned_datasets.items():

        details = cleaning_details[name]

        metrics = details["metrics"]

        original_dtypes = details["original_dtypes"]

        missing_summary = details["missing_summary"]

        # ------------------------------------------
        # Missing Values Report
        # ------------------------------------------

        for col in df.columns:

            missing_before = int(
                missing_summary[col]
            )

            missing_after = int(
                df[col].isnull().sum()
            )

            missing_reports.append({

                "dataset": name,

                "column": col,

                "missing_before": missing_before,

                "missing_after": missing_after,

                "missing_handled": max(
                    0,
                    missing_before - missing_after
                )

            })

        # ------------------------------------------
        # Duplicate Records Report
        # ------------------------------------------

        duplicate_reports.append({

            "dataset": name,

            "original_records": metrics["original_records"],

            "duplicates_removed": metrics["duplicates_removed"],

            "cleaned_records": metrics["cleaned_records"]

        })

        # ------------------------------------------
        # Data Type Validation Report
        # ------------------------------------------

        for col in df.columns:

            original_type = original_dtypes.get(
                col,
                "unknown"
            )

            final_type = str(df[col].dtype)

            dtype_reports.append({

                "dataset": name,

                "column": col,

                "original_data_type": original_type,

                "final_data_type": final_type,

                "type_corrected": (
                    original_type != final_type
                ),

                "missing_values": int(
                    df[col].isnull().sum()
                )

            })

        # ------------------------------------------
        # Data Quality Report
        # ------------------------------------------

        quality_reports.append({

            "dataset": name,

            **metrics,

            "total_columns": len(df.columns),

            "duplicate_records_after_cleaning": int(
                df.duplicated().sum()
            ),

            "memory_usage_mb": round(
                df.memory_usage(deep=True).sum()
                / (1024 ** 2),
                2
            )

        })

        # ------------------------------------------
        # Data Integration Readiness Report
        # ------------------------------------------

        student_id_exists = (
            "student_id" in df.columns
        )

        integration_reports.append({

            "dataset": name,

            "total_records": len(df),

            "student_id_exists": student_id_exists,

            "student_id_missing": (
                int(df["student_id"].isnull().sum())
                if student_id_exists
                else None
            ),

            "unique_student_ids": (
                int(df["student_id"].nunique())
                if student_id_exists
                else None
            ),

            "duplicate_student_ids": (
                int(df["student_id"].duplicated().sum())
                if student_id_exists
                else None
            )

        })

    # ------------------------------------------
    # Save All Five Reports
    # ------------------------------------------

    reports = {

        "missing_values_report.csv": missing_reports,

        "duplicate_records_report.csv": duplicate_reports,

        "data_type_validation_report.csv": dtype_reports,

        "data_quality_report.csv": quality_reports,

        "data_integration_report.csv": integration_reports

    }

    os.makedirs(REPORT_DIR, exist_ok=True)

    for filename, report_data in reports.items():

        report_path = os.path.join(
            REPORT_DIR,
            filename
        )

        pd.DataFrame(report_data).to_csv(
            report_path,
            index=False
        )

        print(
            "Report generated:",
            report_path
        )

    print(
        "\nAll five data quality reports generated successfully!"
    )


# ==================================================
# 12. EXECUTE COMPLETE CLEANING PIPELINE
# ==================================================

def run_cleaning_pipeline(datasets, output_dir=None):

    cleaned_datasets = {}

    cleaning_details = {}

    for name, path in datasets.items():

        (
            df,
            metrics,
            original_dtypes,
            missing_summary
        ) = clean_dataset(
            name,
            path,
            output_dir
        )

        cleaned_datasets[name] = df

        cleaning_details[name] = {

            "metrics": metrics,

            "original_dtypes": original_dtypes,

            "missing_summary": missing_summary

        }

    # Generate reports after all datasets are cleaned
    generate_data_quality_reports(
        cleaned_datasets,
        cleaning_details
    )

    print("\n================================")

    print("ALL DATASETS CLEANED SUCCESSFULLY")

    print("ALL FIVE REPORTS GENERATED")

    print("================================")

    return cleaned_datasets
