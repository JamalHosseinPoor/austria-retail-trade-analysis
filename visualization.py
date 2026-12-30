
import os
import matplotlib.pyplot as plt
import pandas as pd


def visualize_retail_data(df):

    if df is None or df.empty:
        print("Error: No data available for visualization!")
        return

    os.makedirs("charts", exist_ok=True)

    # Make a copy
    plot_df = df.copy()

    plot_df = plot_df.sort_values("time")

    # Convert time to datetime if necessary
    plot_df["time"] = pd.to_datetime(plot_df["time"])

    print("\n========== DATA VISUALIZATION ==========")

    # 1. Retail Trade Index
    plt.figure(figsize=(12, 6))

    plt.plot(
        plot_df["time"],
        plot_df["value"],
        marker="o",
        linewidth=2
    )

    plt.title("Austria Retail Trade Index (2023-2026)")
    plt.xlabel("Date")
    plt.ylabel("Index (2021 = 100)")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("charts/retail_index.png")
    plt.show()
    plt.close()

    print("Retail index chart saved.")

    # 2. Monthly Growth (MoM)
    plt.figure(figsize=(12, 6))

    plt.bar(
        plot_df["time"],
        plot_df["mom_change"]
    )

    plt.axhline(y=0, linewidth=1)

    plt.title("Monthly Growth Rate (MoM)")
    plt.xlabel("Date")
    plt.ylabel("Growth (%)")
    plt.grid(axis="y")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("charts/monthly_growth.png")
    plt.show()
    plt.close()

    print("Monthly growth chart saved.")

    # 3. Yearly Growth (YoY)
    plt.figure(figsize=(12, 6))

    plt.plot(
        plot_df["time"],
        plot_df["yoy_change"],
        marker="o",
        linewidth=2
    )

    plt.axhline(y=0, linewidth=1)

    plt.title("Yearly Growth Rate (YoY)")
    plt.xlabel("Date")
    plt.ylabel("Growth (%)")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("charts/yearly_growth.png")
    plt.show()
    plt.close()

    print("Yearly growth chart saved.")

    print("\nAll charts generated successfully!")
