from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import get_route
from .utils import load_fuel_prices
import polyline 

@api_view(['POST'])
def optimize_route(request):
    start = request.data.get('start')
    finish = request.data.get('finish')
    
    route_data = get_route(start, finish)
    fuel_data = load_fuel_prices()

    if 'routes' in route_data:
        route = route_data['routes'][0]
        # Distance conversion: meters to miles
        distance_miles = route['summary']['distance'] * 0.000621371
        geometry_str = route.get('geometry')
        route_points = polyline.decode(geometry_str) if isinstance(geometry_str, str) else []

        optimal_stops = []
        search_radius = 1.0 # Standard highway search radius

        for stop in fuel_data:
            raw_lat = stop.get('latitude')
            raw_lon = stop.get('longitude')
            price_val = stop.get('price', 0)

            if raw_lat and raw_lon:
                try:
                    s_lat = float(raw_lat)
                    s_lon = float(raw_lon)

                    # US Longitude correction
                    if s_lon > 0: s_lon = -s_lon
                    
                    found = False
                    for r_lat, r_lon in route_points[::20]: 
                        if abs(r_lat - s_lat) < search_radius and abs(r_lon - s_lon) < search_radius:
                            found = True
                            break
                    
                    if found:
                        optimal_stops.append({
                            "truckstop": stop.get('truckstop'),
                            "address": stop.get('address'),
                            "city": stop.get('city'),
                            "state": stop.get('state'),
                            "price": price_val
                        })
                except:
                    continue
        
        sorted_stops = sorted(optimal_stops, key=lambda x: x['price'])
        display_stops = sorted_stops[:10] # Top 10 cheapest stops
        
        mpg = 10
        if display_stops:
            avg_fuel_price = sum([s['price'] for s in display_stops]) / len(display_stops)
        else:
            avg_fuel_price = 3.50 # Fallback average US price
            display_stops = [{"truckstop": "No stops found in range", "price": 0.0}]

        total_cost = (distance_miles / mpg) * avg_fuel_price

        return Response({
            "distance_miles": round(distance_miles, 2),
            "total_cost": round(total_cost, 2),
            "fuel_stops": display_stops,
            "stops_found_along_route": len(optimal_stops),
            "vehicle_specs": {
                "efficiency": "10 MPG",
                "max_range": "500 miles"
            }
        })
    
    return Response({"error": "Route not found"}, status=400)