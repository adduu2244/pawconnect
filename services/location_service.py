import math

def calculate_distance_km(lat1, lon1, lat2, lon2):
    if None in (lat1, lon1, lat2, lon2):
        return None
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return round(R * c, 2)

def find_nearest_shelter(latitude, longitude, shelters):
    if not shelters or latitude is None or longitude is None:
        return shelters[0] if shelters else None
    nearest = None
    min_dist = float('inf')
    for shelter in shelters:
        if shelter.latitude is not None and shelter.longitude is not None:
            dist = calculate_distance_km(latitude, longitude, shelter.latitude, shelter.longitude)
            if dist < min_dist:
                min_dist = dist
                nearest = shelter
    return nearest or (shelters[0] if shelters else None)
