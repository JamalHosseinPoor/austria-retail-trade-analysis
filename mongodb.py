
from pymongo import MongoClient, UpdateOne
from pymongo.errors import PyMongoError


def connect_mongodb():

    client = MongoClient(
        "mongodb://localhost:27017/",
        serverSelectionTimeoutMS=5000
    )

    client.admin.command("ping")

    print("MongoDB connection successful!")

    db = client["eurostat_db"]
    collection = db["retail_sales"]

    return client, db, collection


def save_data(collection, df):

    if df is None or df.empty:
        print("No data available to save.")
        return

    records = df.to_dict("records")

    unique_fields = [
        "freq", "indic_bt", "nace_r2",
        "s_adj", "unit", "geo", "time"
    ]

    collection.create_index(
        [(field, 1) for field in unique_fields],
        unique=True
    )

    batch_size = 500

    total_inserted = 0
    total_modified = 0
    total_matched = 0

    print("\n========== MONGODB SAVE ==========")

    try:

        for start in range(0, len(records), batch_size):

            batch = records[start:start + batch_size]
            operations = []

            for record in batch:

                filter_query = {
                    field: record[field]
                    for field in unique_fields
                }

                operations.append(
                    UpdateOne(
                        filter_query,
                        {"$set": record},
                        upsert=True
                    )
                )

            result = collection.bulk_write(
                operations,
                ordered=False
            )

            total_inserted += result.upserted_count
            total_modified += result.modified_count
            total_matched += result.matched_count

            print(
                f"Processed: {min(start + batch_size, len(records))} / {len(records)}"
            )

        print("\n========== SAVE REPORT ==========")
        print("Inserted:", total_inserted)
        print("Modified:", total_modified)
        print("Matched:", total_matched)
        print("Total documents:", collection.count_documents({}))

    except PyMongoError as error:
        print("MongoDB Save Error:", error)
        raise


def get_data(collection):

    records = list(
        collection.find({}, {"_id": 0})
    )

    print("\n========== MONGODB READ ==========")
    print("Documents retrieved:", len(records))

    return records
