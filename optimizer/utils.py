import csv
import os
from django.conf import settings

def load_fuel_prices():
    csv_file_path = os.path.join(settings.BASE_DIR, 'fuel_prices_with_coords.csv')
    
    fuel_data = []
    
    if not os.path.exists(csv_file_path):
        print(f"Error: {csv_file_path} madi nathi. Pehla update_csv.py run karo.")
        return fuel_data

    try:
        with open(csv_file_path, mode='r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            reader.fieldnames = [name.strip() for name in reader.fieldnames]
            
            for row in reader:
                try:
                    data = {
                        'truckstop': row.get('Truckstop Name', 'Unknown'),
                        'address': row.get('Address', ''),
                        'city': row.get('City', ''),
                        'state': row.get('State', ''),
                        'price': float(row.get('Retail Price', 0)),
                        'latitude': row.get('latitude'),
                        'longitude': row.get('longitude')
                    }
                    fuel_data.append(data)
                except (KeyError, ValueError):
                    continue
                    
    except Exception as e:
        print(f"Critical Error: {e}")
        
    return fuel_data