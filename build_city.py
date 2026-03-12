import math
import random

def build_city(population, green_percent, area=50):
    grid_size = 20
    city = [["" for _ in range(grid_size)] for _ in range(grid_size)]
    
    # Define Transit Hub locations
    hubs = [(4,4), (4,15), (15,4), (15,15), (10,10)]
    
    # Base probabilities based on parameters
    green_chance = max(0, min(100, green_percent)) / 100.0
    
    # Higher population means larger residential sprawl and more commercial needs
    residential_radius = 3 + (population / 200000)
    commercial_radius = residential_radius + 2

    for r in range(grid_size):
        for c in range(grid_size):
            if (r, c) in hubs:
                city[r][c] = "hub"
                continue
                
            # Random chance for a park based on user input 'green_percent'
            if random.random() < green_chance:
                city[r][c] = "park"
                continue

            # Calculate distance to nearest Transit Hub
            min_dist = min([math.sqrt((r-h[0])**2 + (c-h[1])**2) for h in hubs])
            
            # Zoning based on distance to hubs and population pressure
            if min_dist < residential_radius:
                city[r][c] = "residential"
            elif min_dist < commercial_radius:
                city[r][c] = "commercial"
            else:
                city[r][c] = "industrial"
                
    return city