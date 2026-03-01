from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from backend.dtwin import simulate_ecosystem
from backend.causal import causal_analysis
from backend.indexer import compute_index_and_risk
from backend.rag import answer_with_rag

app = FastAPI(title="OceanSphere AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/simulate")
async def simulate(request: Request):
    params = await request.json()
    result = simulate_ecosystem(params)
    return result

@app.post("/causal")
async def causal(request: Request):
    params = await request.json()
    result = causal_analysis(params)
    return result

@app.post("/risk")
async def risk(request: Request):
    params = await request.json()
    result = compute_index_and_risk(params)
    return result

@app.post("/explain")
async def explain(request: Request):
    params = await request.json()
    result = answer_with_rag(params.get("question", ""))
    return {"answer": result}

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "OceanSphere AI"}
