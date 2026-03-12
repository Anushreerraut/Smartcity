import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def visualize_city(layout):

    zone_map = {
        "residential": 0,
        "commercial": 1,
        "industrial": 2,
        "park": 3
    }

    grid = []
    for row in layout:
        grid.append([zone_map[cell] for cell in row])

    grid = np.array(grid)

    colors = ["lightblue", "orange", "red", "green"]
    cmap = ListedColormap(colors)

    plt.figure(figsize=(6,6))
    plt.imshow(grid, cmap=cmap)

    plt.title("AI Generated Smart City Layout")

    labels = ["Residential", "Commercial", "Industrial", "Park"]
    cbar = plt.colorbar(ticks=[0,1,2,3])
    cbar.ax.set_yticklabels(labels)

    plt.show()