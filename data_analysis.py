
import pandas as pd


def analyze_retail_data(df):

    if df is None or df.empty:
        print("Error: No data available for analysis!")
        return None

    print("\n========== DATA ANALYSIS ==========")

    analysis_df = df.copy()

    # 1. Prepare date and value columns
    analysis_df["time"] = pd.to_datetime(
        analysis_df["time"],
        errors="coerce"
    )

    analysis_df["value"] = pd.to_numeric(
        analysis_df["value"],
        errors="coerce"
    )

    analysis_df = analysis_df.dropna(
        subset=["time", "value"]
    )

    analysis_df = analysis_df.sort_values("time")

    # 2. Check duplicate months
    duplicate_months = analysis_df["time"].dt.to_period("M").duplicated().sum()

    print("\n========== DATE VALIDATION ==========")
    print("Duplicate months:", duplicate_months)

    if duplicate_months > 0:
        raise ValueError(
            "Duplicate monthly observations found!"
        )

    # 3. Create a continuous monthly timeline
    analysis_df["month"] = analysis_df["time"].dt.to_period("M")

    analysis_df = analysis_df.set_index("month")

    full_months = pd.period_range(
        start=analysis_df.index.min(),
        end=analysis_df.index.max(),
        freq="M"
    )

    missing_months = full_months.difference(
        analysis_df.index
    )

    print("Expected months:", len(full_months))
    print("Available months:", len(analysis_df))
    print("Missing months:", len(missing_months))

    if len(missing_months) > 0:
        print("Missing month list:", list(missing_months))

    analysis_df = analysis_df.reindex(full_months)

    analysis_df.index.name = "month"

    analysis_df["time"] = analysis_df.index.to_timestamp()

    # 4. Calculate monthly growth (MoM)
    analysis_df["mom_change"] = (
        analysis_df["value"].pct_change(fill_method=None) * 100
    )

    # 5. Calculate yearly growth (YoY)
    analysis_df["yoy_change"] = (
        analysis_df["value"].pct_change(
            periods=12,
            fill_method=None
        ) * 100
    )

    # 6. Summary statistics
    print("\n========== SUMMARY STATISTICS ==========")

    print("Average:", round(analysis_df["value"].mean(), 2))
    print("Median:", round(analysis_df["value"].median(), 2))
    print("Minimum:", round(analysis_df["value"].min(), 2))
    print("Maximum:", round(analysis_df["value"].max(), 2))
    print("Standard Deviation:", round(analysis_df["value"].std(), 2))

    # 7. Find highest and lowest months
    valid_df = analysis_df.dropna(subset=["value"])

    highest = valid_df.loc[valid_df["value"].idxmax()]
    lowest = valid_df.loc[valid_df["value"].idxmin()]

    print("\n========== BEST AND WORST MONTH ==========")

    print("Highest month:", highest["time"].strftime("%Y-%m"))
    print("Highest value:", highest["value"])

    print("Lowest month:", lowest["time"].strftime("%Y-%m"))
    print("Lowest value:", lowest["value"])

    # 8. Recent performance
    print("\n========== RECENT PERFORMANCE ==========")

    print(
        analysis_df[
            ["time", "value", "mom_change", "yoy_change"]
        ].tail(12).round(2)
    )

    # 9. Return final DataFrame
    analysis_df = analysis_df.reset_index(drop=True)

    return analysis_df
