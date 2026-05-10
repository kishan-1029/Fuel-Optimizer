def find_cheapest_station(stations):
    return min(stations, key=lambda x: x["price"])