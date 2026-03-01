import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="OceanSphere AI", layout="wide", initial_sidebar_state="expanded")

# --- Clean Sky Blue Modern Design ---
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700;800&display=swap');

    * {
        margin: 0;
        padding: 0;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
        font-weight: 400;
        font-size: 0.95rem;
        color: #1E293B; /* Soft navy */
        background: linear-gradient(135deg, #F0F9FF 0%, #E0F2FE 50%, #BAE6FD 100%) !important;
        letter-spacing: 0.3px;
    }

    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #F0F9FF 0%, #E0F2FE 50%, #BAE6FD 100%) !important;
    }

    /* Premium headings */
    h1 {
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        font-size: 2.2rem !important;
        color: #0F172A !important; /* Soft navy */
        letter-spacing: 0.6px !important;
        line-height: 1.2 !important;
        margin-bottom: 0.4rem !important;
    }
    h2 {
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1.6rem !important;
        color: #1E293B !important;
        letter-spacing: 0.5px !important;
        line-height: 1.3 !important;
    }
    h3 {
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1.25rem !important;
        color: #334155 !important;
        letter-spacing: 0.4px !important;
    }

    /* Body text - clean and readable */
    p, .stMarkdown, .stText {
        font-family: 'Inter', sans-serif !important;
        font-weight: 400 !important;
        color: #1E293B !important;
        line-height: 1.6 !important;
        letter-spacing: 0.2px;
    }

    /* Subtitle styling */
    .stMarkdown p {
        font-size: 0.95rem;
        color: #334155;
        opacity: 0.9;
    }

    /* Sidebar */
    .stSidebar {
        background: linear-gradient(180deg, #E0F2FE 0%, #BAE6FD 100%) !important;
        border-right: 1px solid rgba(14, 165, 233, 0.15);
    }
    .stSidebar h1, .stSidebar h2, .stSidebar h3, .stSidebar p, .stSidebar label {
        color: #0F172A !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab"] {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        color: #475569 !important;
        letter-spacing: 0.3px;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(14, 165, 233, 0.05);
        color: #0284C7 !important;
    }
    .stTabs [data-baseweb="tab--selected"] {
        background: rgba(14, 165, 233, 0.1) !important;
        color: #0F172A !important;
        border-bottom: 3px solid #0284C7 !important;
    }

    /* Premium buttons */
    .stButton>button {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.4px !important;
        background: linear-gradient(135deg, #38BDF8 0%, #0284C7 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.7em 1.6em !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 10px rgba(56, 189, 248, 0.3) !important;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #0EA5E9 0%, #0369A1 100%) !important;
        box-shadow: 0 6px 15px rgba(14, 165, 233, 0.5) !important;
        transform: translateY(-2px) !important;
    }

    /* Metrics */
    .stMetricValue {
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        font-size: 2.2rem !important;
        color: #0284C7 !important;
        letter-spacing: -0.5px;
    }
    .stMetricLabel {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        color: #334155 !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.3px;
    }

    /* Form inputs */
    input[type="text"], input[type="password"] {
        font-family: 'Inter', sans-serif !important;
        font-weight: 400 !important;
        background: #FFFFFF !important;
        color: #0F172A !important;
        border: 1px solid rgba(14, 165, 233, 0.3) !important;
        border-radius: 8px !important;
        padding: 0.75em 1rem !important;
        letter-spacing: 0.2px;
    }
    input[type="text"]::placeholder, input[type="password"]::placeholder {
        color: #94A3B8 !important;
        font-weight: 400;
    }

    /* Sliders */
    input[type=range] {
        accent-color: #0284C7;
    }

    /* Alerts */
    .stAlert, .stSuccess, .stError, .stWarning, .stInfo {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        letter-spacing: 0.3px;
        background: #FFFFFF !important;
        border: 1px solid #BAE6FD !important;
        border-radius: 8px !important;
        color: #0F172A !important;
    }

    /* Code blocks */
    code {
        font-family: 'Monaco', 'Menlo', monospace !important;
        font-weight: 400 !important;
        font-size: 0.85rem !important;
        color: #0284C7 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Ocean Icon & Header ---
st.markdown(
    """
    <div style="text-align: center; margin-top: -1.2rem; margin-bottom: 1rem;">
        <span style="font-size: 3rem;">🌊</span>
    </div>
    """,
    unsafe_allow_html=True,
)

BASE = "http://localhost:8000"

# --- Simple prototype authentication (in-memory) ---
# For production, replace with secure auth (OAuth/JWT, password hashing, HTTPS)
USERS = {
    "admin": "admin",  # example credential: admin/admin
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""


def _rerun():
    """Trigger a Streamlit rerun by using st.rerun() (Streamlit 1.27+)."""
    try:
        st.rerun()
    except AttributeError:
        # Fallback for older Streamlit versions
        pass


st.title("    OceanSphere Digital Twin & Causal Intelligence Platform")


# Show logout in sidebar when authenticated
if st.session_state.logged_in:
    with st.sidebar.expander(f"Signed in as {st.session_state.username}"):
        if st.button("Log out"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            _rerun()
else:
    # Premium centered login card (sky blue theme)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(
            """
            <div style="
                background: #5B8FD4; /* Match screenshot blue card */
                border-radius: 16px;
                padding: 3rem 2rem;
                box-shadow: 0 10px 30px rgba(14, 165, 233, 0.2);
                text-align: center;
                margin-bottom: 1rem;
            ">
                <h1 style="margin-top: 0; color: #0F172A; font-weight: 700; display: flex; align-items: center; justify-content: center; gap: 0.5rem;">
                    🌊 <span style="color: #0F172A;">OceanSphere AI</span> <span style="font-size: 1rem; color: #334155; opacity: 0.7;">🔗</span>
                </h1>
                <p style="color: #334155; font-size: 1.05rem; margin-top: 0.5rem; margin-bottom: 0;">
                    Digital Twin & Causal Intelligence Platform
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            "<h3 style='text-align: center; color: #0284C7; font-weight: 600; margin-bottom: 1.5rem;'>Sign In</h3>",
            unsafe_allow_html=True,
        )
        user = st.text_input("Username", placeholder="admin")
        pwd = st.text_input("Password", type="password", placeholder="••••••••")
        
        _, btn_col, _ = st.columns([1, 1.5, 1])
        with btn_col:
            if st.button("🔓 Sign In", use_container_width=True):
                if USERS.get(user) == pwd:
                    st.session_state.logged_in = True
                    st.session_state.username = user
                    st.success("✅ Signed in successfully!")
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials. Demo: admin/admin")

# login state check
if not st.session_state.logged_in:
    st.stop()
st.sidebar.header("⚙️ Environmental Parameters")
# Use float bounds when step is a float to satisfy Streamlit's type checks
temp = st.sidebar.slider("Temperature (°C)", min_value=0.0, max_value=40.0, value=20.0, step=0.5)
fishing = st.sidebar.slider("Fishing Pressure (0-10)", min_value=0.0, max_value=10.0, value=5.0, step=0.5)
pollution = st.sidebar.slider("Pollution Level (0-10)", min_value=0.0, max_value=10.0, value=1.0, step=0.5)
diversity = st.sidebar.slider("Species Diversity (0-100)", min_value=0, max_value=100, value=70, step=1)

# Create tabs for different features
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Ecosystem Simulation", "📊 Risk Analysis", "🔗 Causal Analysis", "💡 RAG Explanation"])

with tab1:
    st.header("Digital Twin Simulation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Run Simulation", key="sim_btn"):
            with st.spinner("Simulating ecosystem..."):
                response = requests.post(f"{BASE}/simulate", json={
                    "temperature": temp,
                    "fishing_pressure": fishing,
                    "pollution": pollution,
                })
                result = response.json()
                
                # Display results in metrics
                met1, met2, met3 = st.columns(3)
                with met1:
                    st.metric("🌡️ Temperature", f"{result['temperature']:.1f}°C")
                with met2:
                    st.metric("🦐 Plankton Biomass", f"{result['plankton_biomass']:.1f}")
                with met3:
                    st.metric("🐟 Fish Population", f"{result['fish_population']:.1f}")
                
                # Create visualization
                fig = go.Figure()
                variables = ['Temperature', 'Fishing Pressure', 'Pollution', 'Plankton', 'Fish Population']
                values = [
                    result['temperature'] / 40 * 100,  # Normalize to 0-100
                    result['fishing_pressure'] * 10,
                    result['pollution'] * 10,
                    result['plankton_biomass'],
                    result['fish_population']
                ]
                
                fig = go.Figure(data=[go.Bar(
                    x=variables,
                    y=values,
                    marker=dict(color=['#FF6B6B', '#FFA500', '#DC143C', '#228B22', '#4169E1'])
                )])
                fig.update_layout(title="Ecosystem State", yaxis_title="Value", height=400)
                st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.header("Marine Biodiversity Stability Index (MBSI)")
    st.markdown("Real-time risk assessment for ecosystem health")
    
    if st.button("📈 Compute Risk Score", key="risk_btn"):
        with st.spinner("Calculating MBSI..."):
            response = requests.post(f"{BASE}/risk", json={
                "temperature": temp,
                "fishing_pressure": fishing,
                "pollution": pollution,
                "species_diversity": diversity,
            })
            result = response.json()
            mbsi = result['mbsi']
            risk = result['risk_level']
            
            # Color-code based on risk level
            color = "🟢" if risk == "Low" else ("🟡" if risk == "Moderate" else "🔴")
            
            # Display gauge chart
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=mbsi,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "MBSI Score"},
                delta={'reference': 70},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 40], 'color': "lightcoral"},
                        {'range': [40, 70], 'color': "lightyellow"},
                        {'range': [70, 100], 'color': "lightgreen"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            fig.update_layout(height=400)
            
            col1, col2 = st.columns(2)
            with col1:
                st.plotly_chart(fig, use_container_width=True)
            with col2:
                st.metric("Risk Level", f"{color} {risk}", delta=f"MBSI: {mbsi:.1f} / 100")
                st.markdown(f"""
                ### Impact Breakdown
                - **Temp Impact:** {result['breakdown']['temperature_impact']:.2f}
                - **Fishing Impact:** {result['breakdown']['fishing_impact']:.2f}
                - **Pollution Impact:** {result['breakdown']['pollution_impact']:.2f}
                - **Diversity Bonus:** +{result['breakdown']['diversity_bonus']:.2f}
                """)

with tab3:
    st.header("Causal AI Engine")
    st.markdown("Root cause analysis: identify the true cause-effect relationships")
    
    if st.button("🔗 Run Causal Analysis", key="causal_btn"):
        with st.spinner("Analyzing causal chains..."):
            response = requests.post(f"{BASE}/causal", json={
                "temperature": temp,
                "fishing_pressure": fishing,
                "pollution": pollution,
            })
            result = response.json()
            
            st.subheader("Detected Causal Chains")
            for i, chain in enumerate(result['causal_chains'], 1):
                st.markdown(f"**Chain {i}:** {chain}")

with tab4:
    st.header("RAG-Powered Explainable AI")
    st.markdown("Evidence-based answers using retrieval-augmented generation")
    
    col1, col2 = st.columns([4, 1])
    with col1:
        question = st.text_input("Ask a question about marine sustainability", placeholder="E.g., Why is biodiversity declining?")
    with col2:
        ask_btn = st.button("🔍 Ask", key="rag_btn")
    
    if ask_btn and question:
        with st.spinner("Retrieving answer..."):
            response = requests.post(f"{BASE}/explain", json={"question": question})
            answer = response.json().get("answer", "No answer found")
            st.info(answer)
    
    st.divider()
    st.subheader("Knowledge Base Topics")
    topics = ["Biodiversity", "Temperature Effects", "Pollution", "Fishing Pressure", "Ecosystem Stability"]
    st.write("Try asking about: " + ", ".join(topics))
