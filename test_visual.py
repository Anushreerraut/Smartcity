from build_city import build_city
from visualize import visualize_city

city = build_city(
    population=500000,
    area=50,
    green_percent=20
)

visualize_city(city["layout"])