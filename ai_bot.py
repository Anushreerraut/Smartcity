import random

def get_ai_response(query: str, current_metrics: dict = None) -> str:
    query = query.lower()
    
    # Simple simulated intelligence based on keyword matching
    if any(word in query for word in ["hello", "hi", "hey"]):
        return "Greetings! I am the CIVIS AI assistant. I can analyze the simulation metrics or explain city features. How can I help you optimize your city today?"
        
    if "sustainability" in query:
        sus_score = current_metrics.get("sustainability_score", "--") if current_metrics else "--"
        return f"To increase sustainability, you should increase the Green Ratio (%) or decrease the Population density to lower industrial requirements. Current Sustainability Score: {sus_score}."
        
    if "green" in query or "park" in query:
        return "Green spaces significantly boost public health and offset CO2 emissions from industrial zones. A healthy city usually targets a 30-40% Green Ratio."
        
    if "hub" in query or "transit" in query:
        return "Transit Hubs are glowing purple beacons in the simulation. They represent advanced public transportation nodes. Properties near them gain a massive ROI bonus!"
        
    if "co2" in query or "pollution" in query:
        return "CO2 Impact is driven by the density of industrial zones. Use fewer industrial buildings or more parks to lower your CO2 output."
        
    if "roi" in query or "money" in query or "revenue" in query:
        return "Your ROI is determined by the size of commercial and industrial zones. To maximize revenue, build a densely populated city with minimal parks, but beware the sustainability penalty."
        
    if "metrics" in query or "status" in query:
        if current_metrics:
            return f"Current City Status: Sustainability is at {current_metrics.get('sustainability_score')}%. The fiscal ROI is {current_metrics.get('roi_index')} generating {current_metrics.get('net_revenue')}."
        return "I need you to generate a city topology first before I can report on the metrics."

    if "industry" in query or "factory" in query:
         return "Industrial zones appear as gray buildings with smokestacks or storage tanks. They drive high revenue but penalize sustainability."
        
    # Default fallback
    responses = [
        "Analyzing parameters... That is an interesting query, but I only have access to urban planning data. Ask me about sustainability, zoning, or ROI.",
        "My sensors suggest you should adjust the target parameters and run another simulation to see the impact.",
        "I am an expert in Smartcity topologies. Would you like me to explain how Transit Hubs work?",
        "Please specify your query regarding the current simulation metrics or zoning algorithms."
    ]
    return random.choice(responses)
