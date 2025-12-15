import math

# it will mark river coordinates (x, y)
RIVERS = {
    "River_A": (10, 20),
    "River_B": (40, 60),
    "River_C": (70, 30)
}

def nearest_river(drone_pos):
    min_dist = float("inf")
    nearest = None

    for river, pos in RIVERS.items():
        dist = math.dist(drone_pos, pos)
        if dist < min_dist:
            min_dist = dist
            nearest = river

    return nearest, round(min_dist, 2)

# Additional function to assess danger zones colour cordinates hai isme 
def danger_zone(water_level, predicted_level):
    if water_level > 3.5 or predicted_level > 4.0:
        return "🔴 HIGH DANGER ZONE"
    elif water_level > 2.5:
        return "🟠 MEDIUM DANGER ZONE"
    else:
        return "🟢 SAFE ZONE"
