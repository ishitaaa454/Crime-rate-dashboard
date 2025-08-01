"""
India State Coordinates for Map Visualizations
Contains latitude and longitude coordinates for Indian states
"""

# State coordinates (approximate center points)
INDIA_STATE_COORDINATES = {
    'ANDHRA PRADESH': {'lat': 15.9129, 'lon': 79.7400},
    'ARUNACHAL PRADESH': {'lat': 28.2180, 'lon': 94.7278},
    'ASSAM': {'lat': 26.2006, 'lon': 92.9376},
    'BIHAR': {'lat': 25.0961, 'lon': 85.3131},
    'CHHATTISGARH': {'lat': 21.2787, 'lon': 81.8661},
    'GOA': {'lat': 15.2993, 'lon': 74.1240},
    'GUJARAT': {'lat': 22.2587, 'lon': 71.1924},
    'HARYANA': {'lat': 29.0588, 'lon': 76.0856},
    'HIMACHAL PRADESH': {'lat': 31.1048, 'lon': 77.1734},
    'JAMMU & KASHMIR': {'lat': 33.7782, 'lon': 76.5762},
    'JHARKHAND': {'lat': 23.6102, 'lon': 85.2799},
    'KARNATAKA': {'lat': 15.3173, 'lon': 75.7139},
    'KERALA': {'lat': 10.8505, 'lon': 76.2711},
    'MADHYA PRADESH': {'lat': 23.5937, 'lon': 78.9629},
    'MAHARASHTRA': {'lat': 19.7515, 'lon': 75.7139},
    'MANIPUR': {'lat': 24.6637, 'lon': 93.9063},
    'MEGHALAYA': {'lat': 25.4670, 'lon': 91.3662},
    'MIZORAM': {'lat': 23.7307, 'lon': 92.7183},
    'NAGALAND': {'lat': 26.1584, 'lon': 94.5624},
    'ODISHA': {'lat': 20.9517, 'lon': 85.0985},
    'PUNJAB': {'lat': 31.1471, 'lon': 75.3412},
    'RAJASTHAN': {'lat': 27.0238, 'lon': 74.2179},
    'SIKKIM': {'lat': 27.5330, 'lon': 88.5122},
    'TAMIL NADU': {'lat': 11.1271, 'lon': 78.6569},
    'TRIPURA': {'lat': 23.9408, 'lon': 91.9882},
    'UTTAR PRADESH': {'lat': 26.8467, 'lon': 80.9462},
    'UTTARAKHAND': {'lat': 30.0668, 'lon': 79.0193},
    'WEST BENGAL': {'lat': 22.9868, 'lon': 87.8550},
    'A & N ISLANDS': {'lat': 11.7401, 'lon': 92.6586},
    'CHANDIGARH': {'lat': 30.7333, 'lon': 76.7794},
    'D & N HAVELI': {'lat': 20.1809, 'lon': 72.8311},
    'DAMAN & DIU': {'lat': 20.3974, 'lon': 72.8328},
    'LAKSHADWEEP': {'lat': 10.5590, 'lon': 72.6358},
    'PUDUCHERRY': {'lat': 11.9416, 'lon': 79.8083}
}

def get_state_coordinates(state_name):
    """Get coordinates for a given state name"""
    return INDIA_STATE_COORDINATES.get(state_name, {'lat': 0, 'lon': 0})

def add_coordinates_to_data(data):
    """Add latitude and longitude coordinates to the dataset"""
    data['latitude'] = data['State'].apply(lambda x: get_state_coordinates(x)['lat'])
    data['longitude'] = data['State'].apply(lambda x: get_state_coordinates(x)['lon'])
    return data 