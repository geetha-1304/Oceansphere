# OceanSphere AI — API Examples

## Base URL
`http://127.0.0.1:8000`

---

## Health Check

Request:
```bash
curl http://127.0.0.1:8000/health
```

Response:
```json
{"status":"ok","service":"OceanSphere AI"}
```

---

## Simulate (Digital Twin)

Request:
```bash
curl -X POST http://127.0.0.1:8000/simulate \
  -H "Content-Type: application/json" \
  -d '{"temperature":22.5, "fishing_pressure":6, "pollution":2}'
```

Response:
```json
{
  "temperature": 22.5,
  "fishing_pressure": 6,
  "pollution": 2,
  "plankton_biomass": 74.0,
  "fish_population": 56.8
}
```

---

## Causal Analysis

Request:
```bash
curl -X POST http://127.0.0.1:8000/causal \
  -H "Content-Type: application/json" \
  -d '{"temperature":24, "fishing_pressure":7, "pollution":3}'
```

Response:
```json
{
  "causal_chains": [
    "Temperature increase → Plankton decrease → Fish population decline"
  ],
  "summary": "Temperature increase → Plankton decrease → Fish population decline"
}
```

---

## Risk Scoring (MBSI)

Request:
```bash
curl -X POST http://127.0.0.1:8000/risk \
  -H "Content-Type: application/json" \
  -d '{"temperature":22, "fishing_pressure":6, "pollution":2, "species_diversity":70}'
```

Response:
```json
{
  "mbsi": 89.0,
  "risk_level": "Low",
  "breakdown": {
    "baseline": 100,
    "temperature_impact": 4,
    "fishing_impact": 18,
    "pollution_impact": 10,
    "diversity_bonus": 27
  }
}
```

---

## RAG Explanation

Request:
```bash
curl -X POST http://127.0.0.1:8000/explain \
  -H "Content-Type: application/json" \
  -d '{"question":"Why is biodiversity declining?"}'
```

Response:
```json
{
  "answer": "Based on marine research: Biodiversity decline is primarily driven by overfishing and pollution."
}
```

---

## Notes
- All endpoints expect/return JSON.
- Use `test_api.py` for a quick automated check of all endpoints.
