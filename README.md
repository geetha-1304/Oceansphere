# 🌊 OceanSphere AI
**A Digital Twin & Causal Intelligence Platform for Marine Sustainability**

---

## 📋 Project Overview

OceanSphere AI is an integrated platform combining digital twin simulation, causal AI, biodiversity risk scoring, and explainable intelligence to support evidence-based marine conservation and sustainable fisheries management.

### Key Features

✅ **Digital Twin Simulation** – Interactive "what-if" scenarios for ecosystem changes  
✅ **Causal AI Engine** – Root cause analysis for environmental effects  
✅ **MBSI Index** – Marine Biodiversity Stability Index for risk assessment  
✅ **RAG Explanation Layer** – Evidence-based, transparent AI answers  
✅ **Real-time Dashboard** – Streamlit web interface with live analytics  

---

## 🛠️ Quick Start

### Prerequisites
- Python 3.10+
- pip or conda

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd Oceansphere
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Platform

**Terminal 1 – Start Backend API:**
```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2 – Start Frontend UI:**
```bash
streamlit run frontend.py
```

Open your browser to **http://localhost:8501**

---

## 📊 Platform Architecture

```
OceanSphere AI/
├── main.py                 # FastAPI backend entry point
├── frontend.py            # Streamlit web interface
├── requirements.txt       # Python dependencies
├── backend/
│   ├── __init__.py
│   ├── dtwin.py           # Digital Twin simulator
│   ├── causal.py          # Causal analysis engine
│   ├── indexer.py         # MBSI calculator & risk scoring
│   └── rag.py             # RAG explanation layer
└── README.md              # This file
```

---

## 🧭 Architecture Diagram

See the UML class diagram for core services: [docs/UML_CLASS_DIAGRAM.md](docs/UML_CLASS_DIAGRAM.md)

Rendered diagram (SVG):

![UML Core Services](docs/assets/uml_core_services.mmd)


## 🔌 API Endpoints

### Health Check
```
GET /health
```
Returns: `{"status": "ok", "service": "OceanSphere AI"}`

### Ecosystem Simulation
```
POST /simulate
Body: {
  "temperature": 22.5,
  "fishing_pressure": 6,
  "pollution": 2
}
```

### Causal Analysis
```
POST /causal
Body: {
  "temperature": 22.5,
  "fishing_pressure": 6,
  "pollution": 2
}
```

### Risk Scoring (MBSI)
```
POST /risk
Body: {
  "temperature": 22.5,
  "fishing_pressure": 6,
  "pollution": 2,
  "species_diversity": 70
}
```

### RAG Explanation
```
POST /explain
Body: {
  "question": "Why is biodiversity declining?"
}
```

---

## 🎯 How to Use

### 1. **Set Environmental Parameters**
   Use the sidebar sliders to adjust:
   - Temperature (0-40°C)
   - Fishing Pressure (0-10)
   - Pollution Level (0-10)
   - Species Diversity (0-100)

### 2. **Run Simulations**
   Click buttons to:
   - Run ecosystem simulation
   - Compute risk score
   - Analyze causal chains
   - Ask RAG questions

### 3. **Interpret Results**
   - **MBSI Score**: Overall ecosystem stability (0-100)
   - **Risk Level**: Low / Moderate / High
   - **Causal Chains**: Root causes of ecosystem changes
   - **RAG Answers**: Evidence-based explanations

---

## 🚀 Future Enhancements

- [ ] Integration with FAISS for true vector-based RAG
- [ ] LLM integration (HuggingFace models)
- [ ] Time-series simulation and forecasting
- [ ] Advanced causal graphs (DoWhy library)
- [ ] MongoDB database for historical data
- [ ] Multi-region comparison dashboard
- [ ] Export simulation results to PDF/Excel
- [ ] SHAP explainability for model predictions

---

## 📚 Technology Stack

- **Backend**: FastAPI, Python 3.12
- **Frontend**: Streamlit, Plotly
- **Visualization**: Plotly Express
- **Data**: Pandas, NumPy
- **API**: Uvicorn ASGI server

---

## 📝 Implementation Notes

### Digital Twin (`backend/dtwin.py`)
- Simple mechanistic model: `plankton = f(temperature, pollution)`
- Fish population depends on plankton + fishing pressure
- Can be extended with time-series and more parameters

### Causal Analysis (`backend/causal.py`)
- Rule-based causal inference (current MVP)
- Can integrate DoWhy or Bayesian networks for production

### MBSI Index (`backend/indexer.py`)
- Weighted composite: `MBSI = baseline - temp_impact - fishing_impact - pollution_impact + diversity_bonus`
- Calibration needed with domain experts

### RAG Layer (`backend/rag.py`)
- Keyword-based knowledge base (MVP)
- Future: FAISS vector DB + HuggingFace embeddings + LLM

---

## 🌍 Use Cases

- 🎣 **Fisheries Management**: Predict sustainable catch limits
- 🌊 **Marine Conservation**: Identify biodiversity hotspots at risk
- 📋 **Policy Support**: Evidence-based marine spatial planning
- 🔬 **Research**: Hypothesis testing for ecosystem dynamics
- ⚠️ **Early Warning**: Flag emerging ecosystem instability

---

## 📄 License

Open source. Community contributions welcome!

---

## 🤝 Contributing

To extend OceanSphere:
1. Fork or clone the repo
2. Create feature branch
3. Add improvements to backend modules or frontend
4. Test thoroughly
5. Submit pull request

---

**Questions?** Check the docstrings in each module. 🔍