# 📋 OceanSphere AI - Quick Reference

## Status Dashboard

| Component | Status | Port | Access |
|-----------|--------|------|--------|
| Backend API | ✅ Running | 8000 | http://127.0.0.1:8000 |
| Frontend UI | ✅ Running | 8501 | http://localhost:8501 |
| All Tests | ✅ Passing | - | `python test_api.py` |

---

## API Endpoints Cheat Sheet

### Health Check
```bash
GET /health
```
Response: `{"status":"ok","service":"OceanSphere AI"}`

### Simulate Ecosystem
```bash
POST /simulate
{
  "temperature": 22,
  "fishing_pressure": 6,
  "pollution": 2
}
```
Response: `{plankton_biomass, fish_population, ...}`

### Causal Analysis
```bash
POST /causal
{
  "temperature": 22,
  "fishing_pressure": 6,
  "pollution": 2
}
```
Response: `{causal_chains: ["chain1", "chain2", ...]}`

### Compute Risk
```bash
POST /risk
{
  "temperature": 22,
  "fishing_pressure": 6,
  "pollution": 2,
  "species_diversity": 70
}
```
Response: `{mbsi: 75.5, risk_level: "Low", breakdown: {...}}`

### Get RAG Answer
```bash
POST /explain
{
  "question": "Why is biodiversity declining?"
}
```
Response: `{answer: "Based on marine research: ..."}`

---

## File Structure

```
Oceansphere/
├── main.py                 # ← Start here (FastAPI app)
├── frontend.py             # ← Streamlit dashboard
├── config.py               # ← Configuration
├── requirements.txt        # ← Dependencies
├── test_api.py             # ← Run tests
├── README.md               # ← Full docs
├── ROADMAP.md              # ← What's next
├── GETTING_STARTED.md      # ← How to iterate
│
├── backend/
│   ├── __init__.py
│   ├── dtwin.py            # Ecosystem simulator
│   ├── causal.py           # Causal inference
│   ├── indexer.py          # Risk calculator
│   └── rag.py              # Q&A engine
```

---

## Common Workflows

### Start Everything
```bash
# Terminal 1
cd Oceansphere
uvicorn main:app --reload

# Terminal 2
streamlit run frontend.py

# Then open browser
http://localhost:8501
```

### Test All Endpoints
```bash
python test_api.py
```
✅ Outputs pass/fail for all 5 endpoints

### Edit Simulation Model
```bash
# File: backend/dtwin.py (lines 1-19)
# Change equations, auto-reloads
# Test via: POST /simulate or frontend tab
```

### Add Q&A Topic
```bash
# File: backend/rag.py (lines 10-20)
knowledge_base = {
    "new_topic": "New answer here",
}
# Test via: frontend "Ask" button
```

### Change Risk Formula
```bash
# File: backend/indexer.py (lines 20-30)
# Modify MBSI calculation
# Test via: POST /risk or frontend tab
```

---

## Dashboard Features

| Tab | Feature | Input | Output |
|-----|---------|-------|--------|
| 🎯 Simulation | Digital Twin | Temp, Fishing, Pollution | Plankton, Fish biomass (bar chart) |
| 📊 Risk Analysis | MBSI Index | All params + diversity | Risk score (gauge chart), Level |
| 🔗 Causal | Root causes | Environmental params | Causal chains (text list) |
| 💡 Explanation | Q&A | Question text | Evidence-based answer |

---

## Parameter Ranges

| Parameter | Min | Default | Max |
|-----------|-----|---------|-----|
| Temperature | 0°C | 20°C | 40°C |
| Fishing Pressure | 0 | 5 | 10 |
| Pollution | 0 | 1 | 10 |
| Species Diversity | 0 | 70 | 100 |

---

## Risk Level Interpretation

| Risk | MBSI | Emoji | Action |
|------|------|-------|--------|
| Low | ≥ 70 | 🟢 | Ecosystem thriving |
| Moderate | 40-70 | 🟡 | Monitor closely |
| High | < 40 | 🔴 | Urgent intervention needed |

---

## Key Metrics Explained

**MBSI (Marine Biodiversity Stability Index)**
- Scale: 0-100
- Formula: `baseline - temp_impact - fishing_impact - pollution_impact + diversity_bonus`
- Higher = healthier ecosystem

**Causal Chain**
- Shows direct cause-effect relationships
- Example: "Temperature ↑ → Plankton ↓ → Fish Population ↓"

**Risk Level**
- Classification based on MBSI score
- Used for policy decisions

---

## Debugging Checklist

- [ ] Is backend running? `curl http://127.0.0.1:8000/health`
- [ ] Is frontend running? `streamlit run frontend.py`
- [ ] Do tests pass? `python test_api.py`
- [ ] Are imports working? `python -c "import main; print('OK')"`
- [ ] Is frontend displaying? http://localhost:8501

---

## Performance Benchmarks

| Operation | Typical Time |
|-----------|--------------|
| Health check | < 50ms |
| Simulation | < 100ms |
| Causal analysis | < 100ms |
| Risk computation | < 100ms |
| RAG lookup | < 50ms |
| Full page load | < 3s |

---

## Future Enhancements (Top 3)

1. **Time-Series Forecasting** - Show ecosystem evolution over months
2. **FAISS Vector RAG** - Better Q&A with document embedding
3. **Causal Graphs** - Visualize cause-effect networks

See `ROADMAP.md` for full backlog.

---

## Support & Questions

**File structure unclear?** → See README.md  
**How to make changes?** → See GETTING_STARTED.md  
**What features come next?** → See ROADMAP.md  
**Test not passing?** → Run `test_api.py` to diagnose  
**Documentation?** → Check docstrings in each .py file  

---

**Version:** 0.1.0 (MVP)  
**Status:** ✅ Fully Operational  
**Last Update:** February 28, 2026  

🌊 *Happy iterating!*
