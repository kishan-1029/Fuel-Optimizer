import pandas as pd
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
import time

def main():
    print("Starting Geocoding process... Please wait.")
    df = pd.read_csv('fuel_prices.csv')
    
    geolocator = Nominatim(user_agent="fuel_optimizer_task")
    geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1)

    cache = {}

    def get_lat_lon(row):
        location_str = f"{row['City']}, {row['State']}"
        if location_str in cache:
            return cache[location_str]
        
        try:
            print(f"Fetching: {location_str}")
            loc = geocode(location_str)
            if loc:
                res = (loc.latitude, loc.longitude)
                cache[location_str] = res
                return res
        except:
            pass
        return None, None

    # Apply calculation
    coords = df.apply(get_lat_lon, axis=1)
    df[['latitude', 'longitude']] = pd.DataFrame(coords.tolist(), index=df.index)

    # Save to new file
    df.to_csv('fuel_prices_with_coords.csv', index=False)
    print("Process Complete! 'fuel_prices_with_coords.csv' has been created.")

if __name__ == "__main__":
    main()