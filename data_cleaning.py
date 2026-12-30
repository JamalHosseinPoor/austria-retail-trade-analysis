
import pandas as pd


def clean_retail_data(df):

    if df is None or df.empty:
        print("Error: Dataset is empty!")
        return None

    print("\n========== DATA CLEANING ==========")

    clean_df = df.copy()

    print("Original rows:", len(clean_df))

    # 1. Remove duplicate records
    clean_df = clean_df.drop_duplicates()

    print("After removing duplicates:", len(clean_df))

    # 2. Convert value to numeric
    clean_df["value"] = pd.to_numeric(
        clean_df["value"],
        errors="coerce"
    )

    # 3. Remove rows with missing required values
    required_columns = [
        "indic_bt", "nace_r2", "s_adj",
        "unit", "geo", "time", "value"
    ]

    clean_df = clean_df.dropna(subset=required_columns)

    # 4. Select Austrian retail trade data
    clean_df = clean_df[
        (clean_df["indic_bt"] == "NETTUR") &
        (clean_df["nace_r2"] == "G47") &
        (clean_df["s_adj"] == "SCA") &
        (clean_df["unit"] == "I21") &
        (clean_df["geo"] == "AT")
    ].copy()

    print("After filtering:", len(clean_df))

    # 5. Convert time column to datetime
    clean_df["time"] = pd.to_datetime(
        clean_df["time"],
        format="%Y-%m",
        errors="coerce"
    )

    clean_df = clean_df.dropna(subset=["time"])

    # 6. Sort data by date
    clean_df = clean_df.sort_values(
        by="time"
    ).reset_index(drop=True)

    print("\n========== CLEANING REPORT ==========")
    print("Final rows:", len(clean_df))
    print("Missing values:", clean_df.isnull().sum().sum())
    print("Duplicate rows:", clean_df.duplicated().sum())

    return clean_df
