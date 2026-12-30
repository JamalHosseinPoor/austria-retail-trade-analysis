
import requests
import pandas as pd
import numpy as np


def fetch_eurostat_data():

    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_trtu_m"

    params = {
        "geo": "AT",
        "lang": "EN",
        "sinceTimePeriod": "2023-01"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        print("HTTP Status:", response.status_code)

        if response.status_code == 200:

            print("API connection successful!")

            data = response.json()

            dimension_ids = data["id"]
            dimension_sizes = data["size"]

            dimension_codes = {}

            for dimension in dimension_ids:

                info = data["dimension"][dimension]
                categories = info["category"]["index"]

                ordered_categories = sorted(
                    categories.items(),
                    key=lambda item: item[1]
                )

                dimension_codes[dimension] = [
                    code for code, index in ordered_categories
                ]

            values = data.get("value", {})

            if isinstance(values, dict):
                observations = values.items()

            elif isinstance(values, list):
                observations = enumerate(values)

            else:
                observations = []

            records = []

            for flat_index, value in observations:

                coordinates = np.unravel_index(
                    int(flat_index),
                    dimension_sizes,
                    order="C"
                )

                record = {}

                for i, dimension in enumerate(dimension_ids):

                    position = coordinates[i]

                    record[dimension] = (
                        dimension_codes[dimension][position]
                    )

                record["value"] = value

                records.append(record)

            df = pd.DataFrame(records)

            print("Data extraction successful!")
            print("Dataset shape:", df.shape)

            return df

        else:
            print("API Error:", response.status_code)
            return None

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)
        return None

    except (KeyError, ValueError, TypeError) as error:
        print("Data Processing Error:", error)
        return None
