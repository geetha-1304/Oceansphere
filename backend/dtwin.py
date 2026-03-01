def simulate_ecosystem(params):
    """
    Simulates marine ecosystem response to environmental changes.
    
    Simple causal model:
    - Higher temperature reduces plankton
    - Fishing pressure reduces fish population
    - Pollution reduces both plankton and fish
    """
    temp = params.get("temperature", 20)
    fish_pressure = params.get("fishing_pressure", 5)
    pollution = params.get("pollution", 1)

    # Baseline values
    plankton = max(0, 100 - (temp - 20) * 3 - pollution * 10)
    fish_pop = max(0, 100 - fish_pressure * 8 + plankton * 0.2 - pollution * 5)

    return {
        "temperature": temp,
        "fishing_pressure": fish_pressure,
        "pollution": pollution,
        "plankton_biomass": round(plankton, 2),
        "fish_population": round(fish_pop, 2),
    }
