
import pandas as pd


def analyze_retail_data(df):

    if df is None or df.empty:
        print("No data available!")
        return None

    df = df.copy()

    # Clean data
    df["time"] = pd.to_datetime(df["time"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    # Remove rows with missing time or value
    df = df.dropna(subset=["time", "value"])
    df = df.sort_values("time")

    # Check duplicate months
    df["month"] = df["time"].dt.to_period("M")

    if df["month"].duplicated().any():
        print("Duplicate months found!")
        return None

    # Check missing months
    df = df.set_index("month")

    months = pd.period_range(
        df.index.min(),
        df.index.max(),
        freq="M"
    )

    df = df.reindex(months)

    print("Missing months:", df["value"].isna().sum())

    df["time"] = df.index.to_timestamp()

    # Calculate growth
    df["mom_change"] = df["value"].pct_change() * 100
    df["yoy_change"] = df["value"].pct_change(12) * 100

    # Summary
    print("\n========== SUMMARY ==========")
    print(df["value"].describe().round(2))

    # Highest and lowest values
    print("\nHighest value:", df["value"].max())
    print("Lowest value:", df["value"].min())

    # Recent data
    print("\n========== RECENT DATA ==========")
    print(df[["time", "value", "mom_change", "yoy_change"]].tail(12).round(2))

    return df.reset_index(drop=True)
