import pandas as pd

CSV_PATH = "fuel_prices.csv"

def load_fuel_stations():
    df = pd.read_csv(CSV_PATH)

    stations = []

    for _, row in df.iterrows():
        stations.append({
            "name": row["OPIS Truckstop"],
            "city": row["City"],
            "state": row["State"],
            "price": row["Retail Price"]
        })

    return stations