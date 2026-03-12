def calculate_metrics(layout, total_area, population, green_percent):
    counts = {"residential": 0, "commercial": 0, "industrial": 0, "park": 0, "hub": 0}
    for row in layout:
        for cell in row:
            if cell in counts: counts[cell] += 1

    # Bonus: Property value increases if within 2 blocks of a Hub (Rocket)
    # This simulates real-world demand for transit access
    transit_bonus = counts["hub"] * 5000
    revenue = (counts["commercial"] * 3000) + (counts["industrial"] * 4000) + transit_bonus
    
    # Calculate more dynamic sustainability based on inputs
    base_sus = 50 + (green_percent * 0.5)
    indus_penalty = min(30, counts["industrial"] * 2)
    sustainability = max(0, min(100, int(base_sus - indus_penalty)))
    
    # Determine CO2 Impact text based on the math
    co2_status = "High Warning"
    if sustainability > 80: co2_status = "Ultra-Low"
    elif sustainability > 60: co2_status = "Neutral"
    elif sustainability > 40: co2_status = "Elevated"
    
    return {
        "sustainability_score": sustainability,
        "roi_index": f"x{round(revenue/60000, 2)}",
        "net_revenue": f"${revenue:,}",
        "co2_impact": co2_status
    }