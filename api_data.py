import requests
import pandas as pd
import numpy as np


def fetch_eurostat_data():

    # Set API URL and parameters
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_trtu_m"

    params = {
        "geo": "AT",
        "lang": "EN",
        "sinceTimePeriod": "2023-01"
    }

    try:
        # Send API request
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        # Read API response
        data = response.json()

        # Get dimension names and sizes
        dimensions = data["id"]
        sizes = data["size"]

        records = []
        dimension_values = {}

        # Get and sort dimension categories
        for dim in dimensions:
            categories = data["dimension"][dim]["category"]["index"]
            categories = sorted(categories, key=categories.get)
            dimension_values[dim] = categories

        # Get observation values
        values = data.get("value", {})

        if isinstance(values, dict):
            values = values.items()
        else:
            values = enumerate(values)

        # Convert data into records
        for index, value in values:

            # Get the position of each value
            positions = np.unravel_index(int(index), sizes, order="C")

            record = {}

            # Match positions with dimension values
            for i, dim in enumerate(dimensions):
                record[dim] = dimension_values[dim][positions[i]]

            # Add observation value
            record["value"] = value
            records.append(record)

        # Create DataFrame
        df = pd.DataFrame(records)

        print("Data extraction successful!")
        print("Dataset shape:", df.shape)

        return df

    except Exception as error:
        # Handle errors
        print("Error:", error)
        return None
