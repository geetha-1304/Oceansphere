"""
Configuration and setup guide for OceanSphere AI
"""

# API Configuration
API_HOST = "127.0.0.1"
API_PORT = 8000
API_BASE_URL = f"http://{API_HOST}:{API_PORT}"

# Frontend Configuration
FRONTEND_PORT = 8501
FRONTEND_URL = f"http://localhost:{FRONTEND_PORT}"

# Simulation Parameters (Defaults)
DEFAULT_TEMPERATURE = 20  # °C
DEFAULT_FISHING_PRESSURE = 5  # 0-10 scale
DEFAULT_POLLUTION = 1  # 0-10 scale
DEFAULT_DIVERSITY = 70  # 0-100 scale

# MBSI Index Thresholds
MBSI_CRITICAL = 40  # Below this = High Risk
MBSI_WARNING = 70   # Above CRITICAL but below this = Moderate risk
MBSI_SAFE = 85      # Above this = Low risk

# Risk Level Definitions
RISK_LEVELS = {
    "Low": {"color": "green", "emoji": "🟢"},
    "Moderate": {"color": "yellow", "emoji": "🟡"},
    "High": {"color": "red", "emoji": "🔴"},
}

# RAG Knowledge Base Topics
RAG_TOPICS = [
    "Biodiversity",
    "Temperature effects",
    "Pollution impacts",
    "Fishing pressure",
    "Ecosystem stability",
]

# Feature flags
ENABLE_CAUSAL_GRAPHS = False  # Set to True when DoWhy is integrated
ENABLE_FAISS_RAG = False      # Set to True when FAISS is integrated
ENABLE_TIME_SERIES = False    # Set to True when time-series simulation is ready
