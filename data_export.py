
import os
import pandas as pd


def export_data(df):

    if df is None or df.empty:
        print("Error: No data available for export!")
        return None

    print("\n========== DATA EXPORT ==========")

    # Create output directory
    os.makedirs("output", exist_ok=True)

    # 1. Export complete analysis dataset
    analysis_file = "output/austria_retail_analysis.csv"

    df.to_csv(
        analysis_file,
        index=False
    )

    print("Analysis dataset exported.")

    # 2. Generate summary statistics
    summary = pd.DataFrame({
        "Metric": [
            "Average",
            "Median",
            "Minimum",
            "Maximum",
            "Standard Deviation",
            "Average MoM Growth (%)",
            "Average YoY Growth (%)"
        ],

        "Value": [
            df["value"].mean(),
            df["value"].median(),
            df["value"].min(),
            df["value"].max(),
            df["value"].std(),
            df["mom_change"].mean(),
            df["yoy_change"].mean()
        ]
    })

    summary_file = "output/summary_statistics.csv"

    summary.to_csv(
        summary_file,
        index=False
    )

    print("Summary statistics exported.")

    # 3. Export recent performance
    recent_columns = [
        "time",
        "value",
        "mom_change",
        "yoy_change"
    ]

    recent_df = df[recent_columns].tail(12)

    recent_file = "output/recent_performance.csv"

    recent_df.to_csv(
        recent_file,
        index=False
    )

    print("Recent performance exported.")

    # 4. Export report
    print("\n========== EXPORT REPORT ==========")

    print("File 1:", analysis_file)
    print("File 2:", summary_file)
    print("File 3:", recent_file)

    print("\nAll files exported successfully!")

    return {
        "analysis": analysis_file,
        "summary": summary_file,
        "recent": recent_file
    }
