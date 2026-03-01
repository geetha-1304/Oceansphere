def compute_index_and_risk(params):
    """
    Computes the Marine Biodiversity Stability Index (MBSI).
    
    MBSI = (baseline - temp_anomaly - fishing_pressure - pollution + diversity_bonus)
    Risk classification:
    - High: MBSI < 40
    - Moderate: 40 <= MBSI < 70
    - Low: MBSI >= 70
    """
    temp = params.get("temperature", 20)
    fishing = params.get("fishing_pressure", 5)
    pollution = params.get("pollution", 1)
    diversity = params.get("species_diversity", 70)
    
    # MBSI formula (0-100 scale)
    baseline = 100
    temp_impact = abs(temp - 20) * 2  # Deviation from optimal 20°C
    fishing_impact = fishing * 3
    pollution_impact = pollution * 5
    diversity_bonus = diversity * 0.3
    
    mbsi = baseline - temp_impact - fishing_impact - pollution_impact + diversity_bonus
    mbsi = max(0, min(mbsi, 100))
    
    # Risk classification
    if mbsi >= 70:
        risk_level = "Low"
    elif mbsi >= 40:
        risk_level = "Moderate"
    else:
        risk_level = "High"
    
    return {
        "mbsi": round(mbsi, 2),
        "risk_level": risk_level,
        "breakdown": {
            "baseline": baseline,
            "temperature_impact": round(temp_impact, 2),
            "fishing_impact": round(fishing_impact, 2),
            "pollution_impact": round(pollution_impact, 2),
            "diversity_bonus": round(diversity_bonus, 2)
        },
        "risk": risk_level  # Keep for backward compatibility
    }
