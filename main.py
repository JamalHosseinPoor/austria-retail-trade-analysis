import pandas as pd
import data_analysis as da
from api_data import fetch_eurostat_data
from mongodb import connect_mongodb, save_data, get_data
from data_cleaning import clean_retail_data
from api_data import fetch_eurostat_data
from visualization import visualize_retail_data
from data_export import export_data
from data_analysis import analyze_retail_data
import os

from mongodb import (
    connect_mongodb,
    save_data,
    get_data
)

from data_cleaning import clean_retail_data
from data_analysis import analyze_retail_data
from visualization import visualize_retail_data
from data_export import export_data


# ==========================================
# CREATE PROJECT DIRECTORIES
# ==========================================

os.makedirs("data", exist_ok=True)
os.makedirs("output", exist_ok=True)
os.makedirs("charts", exist_ok=True)


# ==========================================
# MAIN FUNCTION
# ==========================================

def main():

    print("\n" + "=" * 50)
    print(" AUSTRIA RETAIL TRADE ANALYSIS")
    print("=" * 50)

    client = None

    try:

        # ----------------------------------
        # 1. FETCH DATA FROM EUROSTAT API
        # ----------------------------------

        print("\n[1] Fetching data from Eurostat API...")

        df = fetch_eurostat_data()

        if df is None or df.empty:
            print("Error: Data fetching failed!")
            return

        print("\n========== DATA RECEIVED ==========")
        print("Total rows:", len(df))
        print("Total columns:", len(df.columns))

        df.to_csv(
            "data/eurostat_sales.csv",
            index=False
        )

        print("Raw data exported successfully.")

        # ----------------------------------
        # 2. CONNECT TO MONGODB
        # ----------------------------------

        print("\n[2] Connecting to MongoDB...")

        client, db, collection = connect_mongodb()

        # ----------------------------------
        # 3. SAVE DATA TO MONGODB
        # ----------------------------------

        print("\n[3] Saving data to MongoDB...")

        save_data(collection, df)

        print(
            "Total documents in MongoDB:",
            collection.count_documents({})
        )

        # ----------------------------------
        # 4. RETRIEVE DATA FROM MONGODB
        # ----------------------------------

        print("\n[4] Retrieving data from MongoDB...")

        records = get_data(collection)

        if not records:
            print("Error: No records found in MongoDB!")
            return

        mongo_df = pd.DataFrame(records)

        print("Retrieved rows:", len(mongo_df))

        # ----------------------------------
        # 5. CLEAN DATA
        # ----------------------------------

        print("\n[5] Cleaning data...")

        clean_df = clean_retail_data(mongo_df)

        if clean_df is None or clean_df.empty:
            print("Error: Cleaning returned no data!")
            return

        clean_df.to_csv(
            "data/austria_retail_sales.csv",
            index=False
        )

        print("Clean data exported successfully.")

        # ----------------------------------
        # 6. ANALYZE DATA
        # ----------------------------------

        print("\n[6] Analyzing retail trade data...")

        analysis_df = analyze_retail_data(clean_df)

        if analysis_df is None or analysis_df.empty:
            print("Error: Analysis failed!")
            return

        # ----------------------------------
        # 7. EXPORT DATA AND REPORTS
        # ----------------------------------

        print("\n[7] Exporting analysis results...")

        export_data(analysis_df)

        # ----------------------------------
        # 8. GENERATE VISUALIZATIONS
        # ----------------------------------

        print("\n[8] Generating visualizations...")

        visualize_retail_data(analysis_df)

        # ----------------------------------
        # 9. FINAL PROJECT REPORT
        # ----------------------------------

        print("\n" + "=" * 50)
        print(" PROJECT EXECUTION COMPLETED")
        print("=" * 50)

        print("\n========== EXECUTION SUMMARY ==========")

        print("API records:", len(df))
        print("MongoDB records:", len(mongo_df))
        print("Clean records:", len(clean_df))
        print("Analysis records:", len(analysis_df))

        print("\n========== GENERATED FILES ==========")

        print("data/eurostat_sales.csv")
        print("data/austria_retail_sales.csv")

        print("output/austria_retail_analysis.csv")
        print("output/summary_statistics.csv")
        print("output/recent_performance.csv")

        print("\ncharts/retail_index.png")
        print("charts/monthly_growth.png")
        print("charts/yearly_growth.png")

        print("\nAll project stages completed successfully!")

    except Exception as error:

        print("\n========== PROJECT ERROR ==========")
        print(type(error).__name__, ":", error)

        raise

    finally:

        if client is not None:
            client.close()
            print("\nMongoDB connection closed.")


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
