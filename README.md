# 🚛 Fuel Route Optimizer API

A professional Django-based REST API that calculates the most cost-effective fuel stops along a travel route within the USA, considering vehicle range and fuel efficiency.

## 🌟 Key Features
* **Route Optimization:** Calculates the full route between any two US locations.
* **Smart Fuel Selection:** Identifies the cheapest fuel stations within a specific radius of the travel path.
* **Vehicle Constraints:** Factors in a **500-mile maximum range** and **10 MPG** fuel efficiency.
* **Data Enrichment:** Includes a custom pre-processing script that geocodes raw CSV data (City/State) into precise Latitude/Longitude coordinates for high-performance matching.
* **Fast Response Time:** Uses pre-processed data to ensure API results are returned in milliseconds.

## 🛠️ Tech Stack
* **Backend:** Django, Django REST Framework (DRF)
* **Data Processing:** Pandas, Geopy (Nominatim)
* **Routing API:** [Tame je vapri hoy e API nu naam - ex: OpenRouteService / Google Maps]
* **Utilities:** Polyline (for route decoding)

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.10+
* Virtual Environment (venv)

### 2. Installation
```bash
# Clone the repository
git clone <your-repo-link>
cd Fuel-Optimizer

# Create and activate virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
3. Data Pre-processing (Crucial Step)
The initial dataset only contained City/State names. To optimize performance and accuracy, run the geocoding script to generate coordinates:

Bash
python update_csv.py
This will create fuel_prices_with_coords.csv which the API uses for real-time spatial lookups.

4. Running the Server
Bash
python manage.py runserver
📊 API Usage
Endpoint: POST /api/optimize-route/

Payload:

JSON
{
    "start": "[-118.2437, 34.0522]",
    "finish": "[-95.3698, 29.7604]"
}
Sample Output:

JSON
{
    "distance_miles": 1546.02,
    "total_cost": 431.57,
    "fuel_stops": [
        { "truckstop": "DK", "price": 2.70, "city": "El Paso", "state": "TX" },
        { "truckstop": "CIRCLE K", "price": 2.79, "city": "Schertz", "state": "TX" }
    ],
    "vehicle_specs": {
        "efficiency": "10 MPG",
        "range": "500 miles"
    }
}