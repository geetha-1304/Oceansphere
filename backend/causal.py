def causal_analysis(params):
    """
    Identifies causal chains in the marine ecosystem.
    
    Rule-based causal inference (expandable with doWhy or causal graphs).
    """
    temp = params.get("temperature", 20)
    pollution = params.get("pollution", 1)
    fishing = params.get("fishing_pressure", 5)
    
    causal_effects = []
    
    # Temperature effects
    if temp > 22:
        causal_effects.append("Temperature increase → Plankton decrease → Fish population decline")
    elif temp < 18:
        causal_effects.append("Temperature drop → Slower metabolism → Reduced productivity")
    
    # Pollution effects
    if pollution > 3:
        causal_effects.append("High pollution → Plankton toxicity → Food chain disruption")
    
    # Fishing pressure effects
    if fishing > 7:
        causal_effects.append("Overfishing → Population collapse → Ecosystem imbalance")
    
    if not causal_effects:
        causal_effects.append("No significant causal effects detected at current parameter levels")
    
    return {
        "causal_chains": causal_effects,
        "summary": " | ".join(causal_effects)
    }
