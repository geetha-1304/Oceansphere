# 🌊 OceanSphere AI - Getting Started Guide

## System Status ✅

The OceanSphere platform is **fully operational** with all core components working:

**Backend:** http://127.0.0.1:8000  
**Frontend:** http://localhost:8501  
**All Tests:** ✅ PASSED

---

## What's Running Right Now?

### 1. FastAPI Backend (`main.py`)
```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
- Health check: `/health`
- Simulation: `POST /simulate`
- Causal analysis: `POST /causal`
- Risk scoring: `POST /risk`
- RAG explanations: `POST /explain`

### 2. Streamlit Frontend (`frontend.py`)
```bash
streamlit run frontend.py
```
- 4 interactive tabs
- Real-time parameter sliders
- Plotly visualization charts
- RAG question answering

---

## 🎮 How to Iterate

### Making Changes to Backend
1. Edit the Python file (e.g., `backend/dtwin.py`)
2. Backend auto-reloads (uvicorn --reload)
3. Frontend will see new results on next request
4. No restart needed!

### Making Changes to Frontend
1. Edit `frontend.py`
2. Streamlit auto-reloads
3. Refresh your browser to see changes
4. No restart needed!

---

## 📋 Core Files Overview

### `main.py` - FastAPI Entry Point
- Imports and configures all backend modules
- Sets up CORS middleware
- Defines 5 API endpoints
- **Edit this if:** Adding new endpoints

### `frontend.py` - Streamlit UI
- 4 tabs with different features
- Calls backend APIs via HTTP
- Uses Plotly for charting
- **Edit this if:** Changing UI/visualizations

### `backend/dtwin.py` - Ecosystem Simulator
- Causal model: temperature → plankton → fish
- Simple mechanistic equations
- **Edit this if:** Changing simulation logic

### `backend/causal.py` - Causal Analyzer
- Rule-based causal inference
- Detects cause-effect chains
- **Edit this if:** Adding more causal rules

### `backend/indexer.py` - Risk Scorer
- Calculates MBSI (Biodiversity Stability Index)
- Classifies risk level
- **Edit this if:** Tuning index formula

### `backend/rag.py` - Question Answering
- Knowledge base lookup
- Evidence-based explanations
- **Edit this if:** Adding Q&A knowledge

---

## 🔧 Common Iteration Scenarios

### Scenario 1: "I want to change the MBSI formula"
**File:** `backend/indexer.py`
```python
# Current formula (line 23-24):
mbsi = baseline - temp_impact - fishing_impact - pollution_impact + diversity_bonus

# Edit the weights or calculation here
# Changes take effect immediately on backend reload
```

### Scenario 2: "I want better causal detection"
**File:** `backend/causal.py`
```python
# Add new rules in the causal_analysis function
if temp > 23:
    causal_effects.append("Very high temp impacts...")

# Test via POST request to /causal or use test_api.py
```

### Scenario 3: "I want more graphs on the dashboard"
**File:** `frontend.py`
```python
# Add new Plotly chart in one of the tabs
# Example around line 60-80 (simulation tab)
fig = go.Figure(...)
st.plotly_chart(fig)

# Save → Streamlit auto-reloads → refresh browser
```

### Scenario 4: "I want to answer more questions"
**File:** `backend/rag.py`
```python
knowledge_base = {
    "new_topic": "Explanation text here...",
}
# Any new topic added here is instantly available
```

---

## 🧪 Testing Your Changes

### Quick Test
```bash
python test_api.py
```
Runs all 5 endpoints and shows results in <3 seconds.

### Manual Test
```bash
# Test a specific endpoint
curl -X POST http://127.0.0.1:8000/risk \
  -H "Content-Type: application/json" \
  -d '{"temperature": 25, "fishing_pressure": 8, "pollution": 3, "species_diversity": 65}'
```

### Authentication / Login (Prototype)

This prototype uses an in-memory, demo authentication flow implemented in `frontend.py` for quick local testing.

- **Demo credentials:** `admin` / `admin`
- **Where to change:** Edit the `USERS` dict near the top of `frontend.py` to add or change credentials.
- **How it works:** The Streamlit app shows a sign-in form. On successful sign-in the app sets `st.session_state.logged_in = True` and reveals the dashboard.

Commands to run the app locally:

```bash
streamlit run frontend.py --server.port 8501 --server.address 127.0.0.1
```

Security notes (important):

- This in-memory auth is only for local demos. Do **not** use it in production.
- For production, implement secure authentication (password hashing, OAuth or JWT, HTTPS), and store users in a proper database.
- Consider using `python-dotenv` or a secrets manager to keep credentials out of source control.

Example: replace the demo store in `frontend.py` with a real auth flow or connect to an identity provider.

---

### Interactive Test
1. Go to http://localhost:8501
2. Adjust sliders
3. Click buttons
4. See instant results!

---

## 🚀 Next Steps to Enhance

### Easy (30 mins)
- [ ] Modify causal rules in `backend/causal.py`
- [ ] Add more RAG topics in `backend/rag.py`
- [ ] Change MBSI formula in `backend/indexer.py`

### Medium (2 hours)
- [ ] Add time-series to `backend/dtwin.py`
- [ ] Create new visualization in `frontend.py`
- [ ] Add more ecosystem parameters

### Advanced (Full day)
- [ ] Integrate FAISS in `backend/rag.py`
- [ ] Add causal graph visualization
- [ ] Implement real dataset loading

---

## 📊 Understanding the Data Flow

```
User adjusts sliders
        ↓
frontend.py sends JSON to backend API
        ↓
main.py routes request to backend module
        ↓
backend/[dtwin|causal|indexer|rag].py processes
        ↓
Returns JSON result
        ↓
frontend.py displays with Plotly charts
        ↓
User sees result in browser!
```

---

## 💡 Pro Tips

1. **Use test_api.py frequently** - Validates all endpoints work
2. **Browser DevTools** - Check Network tab to see API responses
3. **Edit docstrings** - Every function has documentation
4. **Backup before big changes** - Save your work!
5. **Incremental testing** - Test after each small change

---

## 🆘 Troubleshooting

### "Backend not responding"
```bash
# Check if server is still running
curl http://127.0.0.1:8000/health
# If not, restart: uvicorn main:app --reload
```

### "Frontend shows old data"
```bash
# Hard refresh browser
Ctrl+Shift+R (or Cmd+Shift+R on Mac)
# Or: Click refresh on Streamlit in top-right
```

### "Import error: ModuleNotFoundError"
```bash
# Install missing package
pip install [package_name]
# Then restart backend and frontend
```

### "Python version mismatch"
```bash
# Check your Python version
python --version
# Should be 3.10+ for all features
```

---

## 📚 Documentation Files

- **README.md** - Full platform overview
- **ROADMAP.md** - Feature roadmap & priorities
- **config.py** - Configuration constants
- **test_api.py** - API test suite
- **requirements.txt** - Python dependencies

---

## 🎯 Your Mission (Pick One!)

### Mission A: Time-Series Master
Add time evolution to the digital twin:
1. Modify `dtwin.py` to track history over days
2. Return array of values instead of single snapshot
3. Plot line chart in frontend

### Mission B: RAG Researcher
Upgrade the explanation layer:
1. Install sentence-transformers and faiss-cpu
2. Create embedding-based search in `rag.py`
3. Get better answers to ecosystem questions

### Mission C: Causal Detective
Enhance causal inference:
1. Add more sophisticated rules in `causal.py`
2. Integrate networkx for graph visualization
3. Show causal DAGs in frontend

### Mission D: Dashboard Designer
Improve the UI:
1. Add new Plotly chart types
2. Create animated visualizations
3. Build risk heatmap for regions

---

**Ready to iterate?** Pick a mission above, make a small change, run `test_api.py`, and see it work! 🚀