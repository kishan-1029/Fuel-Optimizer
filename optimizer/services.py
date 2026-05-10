import requests

ORS_API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImQxYzU0MjY2N2JiMDQwZTJhZDk5M2IzNThiMGY4Njc0IiwiaCI6Im11cm11cjY0In0="

def get_route(start, finish):
    url = "https://api.openrouteservice.org/v2/directions/driving-car"
    
    headers = {
        "Authorization": ORS_API_KEY,
        "Content-Type": "application/json; charset=utf-8"
    }

    body = {
        "coordinates": [start, finish],
        "radiuses": [-1, -1] 
    }

    response = requests.post(url, json=body, headers=headers)
    return response.json()