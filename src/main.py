# Activity 07: The Great City Adventure!
# Your task: Plan a day visiting these locations efficiently

# TODO: Replace this with the new city locations from the README!
# (Example code given)
locations = {
    "Home": (0, 0),
    "Coffee Shop": (2, 3),
    "Museum": (5, 1),
    "Park": (3, 4),
    "Restaurant": (1, 5),
    "Mall": (4, 2)
}

# STUDENT INSTRUCTIONS:
# Replace the locations above with:
# locations = {
#     "Home": (0, 0),
#     "Downtown Library": (1, 4),
#     "Riverside Cafe": (3, 1),
#     "Art Gallery": (5, 3),
#     "Central Park": (2, 5),
#     "Tech Store": (4, 2)
# }

def calculate_travel_time(loc1, loc2):
    """Calculate travel time between locations"""
    x1, y1 = locations[loc1]
    x2, y2 = locations[loc2]
    # Assume 5 minutes per unit distance
    distance = ((x2-x1)**2 + (y2-y1)**2)**0.5
    return distance * 5  # minutes

# TODO: Create your own routes here!
# Try at least 3 different routes to find the most efficient one

# Route 1: Your hand-calculated guess (example code given)
route1 = ["Home", "Coffee Shop", "Museum", 
          "Park", "Restaurant", "Mall", "Home"]

# Route 2: Try a different strategy (example code given)
route2 = ["Home", "Mall", "Museum", 
          "Coffee Shop", "Park", "Restaurant", "Home"]

# Route 3: Add your own creative route!
# route3 = ["Home", "...", "...", "Home"]

# Calculate and compare total times (distances)
def total_time(route):
    """Calculate total travel time for a complete route"""
    time = 0
    for i in range(len(route)-1):
        time += calculate_travel_time(route[i], route[i+1])
    return time

def print_detailed_route(route):
    """Print step-by-step journey with distances"""
    print(f"\nDetailed route: {' -> '.join(route)}")
    total = 0
    for i in range(len(route)-1):
        distance = calculate_travel_time(route[i], route[i+1])
        total += distance
        print(f"  {route[i]} to {route[i+1]}: {distance:.1f} minutes")
    print(f"  Total time: {total:.1f} minutes")
    return total

# Compare routes
print("=== ROUTE COMPARISON ===")
print(f"Route 1 time: {total_time(route1):.1f} minutes")
print(f"Route 2 time: {total_time(route2):.1f} minutes")

# Uncomment these lines when you add route3:
# print(f"Route 3 time: {total_time(route3):.1f} minutes")

print("\n=== DETAILED ANALYSIS ===")
print("\n Route 1 ---------")
print_detailed_route(route1)
print("\n Route 2 ---------")
print_detailed_route(route2)

# TODO, uncomment these lines when you have your route3 in place.
# print("\n Route 3 ---------")
# print_detailed_route(route3)


# print_detailed_route(route3)  # Uncomment when you add route3