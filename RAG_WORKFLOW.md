# RAG Workflow Documentation

## Overview

The OceanSphere platform now includes a **Retrieval-Augmented Generation (RAG)** system that provides intelligent, evidence-based answers to questions about marine sustainability.

### What is RAG?

RAG combines two powerful techniques:

1. **Retrieval**: Find the most relevant documents/information for a user's question
2. **Generation**: Use those retrieved documents as context to generate a comprehensive answer

### Architecture

```
User Question
    ↓
[Semantic Embedding] → Convert question to vector
    ↓
[FAISS Index] → Search for similar documents
    ↓
[Retrieved Documents] → Get top-3 most relevant docs
    ↓
[Answer Generation] → Compile answer with citations
    ↓
User Sees Answer with Sources
```

## Technical Components

### 1. Sentence-Transformers (`sentence-transformers`)

- **Purpose:** Convert text into semantic embeddings (768-dimensional vectors)
- **Model Used:** `all-MiniLM-L6-v2` (fast, efficient, ~22MB)
- **Benefit:** Understands **meaning**, not just keywords
  - Query: "Why are oceans warming?"
  - Keyword match: ❌ Would miss "temperature effects" docs
  - Semantic match: ✅ Finds all temperature-related docs

### 2. FAISS (`faiss-cpu`)

- **Purpose:** Fast similarity search in high-dimensional space
- **Index Type:** `IndexFlatL2` (exact nearest-neighbor search)
- **Performance:** < 1ms query time even with 1000+ documents
- **Scalability:** Can index millions of documents and still be fast

### 3. Knowledge Base

Located in `backend/rag.py`, contains 10+ curated documents covering:

- Biodiversity and ecosystem collapse
- Temperature effects on marine life
- Pollution (microplastics, heavy metals, eutrophication)
- Overfishing and sustainable practices
- Marine Biodiversity Stability Index (MBSI)
- Ocean health and human welfare

Each document has:
- `id`: Unique identifier
- `title`: Short title
- `text`: Full content (embeddings are created from this)

## Code Implementation

### Key Classes and Functions

#### `RAGSystem` Class

```python
rag = RAGSystem(model_name="all-MiniLM-L6-v2")
```

**Methods:**

- `__init__(model_name)`: Initialize embeddings model and FAISS index
- `_build_index()`: Create FAISS index from knowledge base
- `retrieve_documents(query, top_k=3)`: Find top-k similar documents
- `generate_answer(query)`: Create answer with citations

#### `answer_with_rag(question)`

Main entry point used by the FastAPI backend:

```python
from backend.rag import answer_with_rag

answer = answer_with_rag("Why is ocean temperature rising?")
# Returns: "Based on 3 relevant sources: ..."
```

### Graceful Degradation

If FAISS/sentence-transformers are not installed:
- Falls back to **keyword matching** (word overlap)
- Still provides reasonable answers
- No crashes or errors

```python
if FAISS_AVAILABLE and self.model:
    # Use semantic search
else:
    # Use keyword matching fallback
```

## Usage Examples

### Example 1: Temperature Query

**Question:** "How does warming affect fish?"

**Retrieved Documents:**
1. "Temperature Effects on Marine Life" (similarity: 0.95)
2. "Thermal Stress and Migration" (similarity: 0.92)
3. "Biodiversity and Ecosystem Collapse" (similarity: 0.78)

**Generated Answer:**
```
Based on 3 relevant sources:

- Temperature anomalies affect metabolic rates and reproductive cycles 
  in marine organisms. A 2°C rise can reduce plankton biomass by 30%, 
  triggering cascading effects through the food chain...

- Many fish species migrate to cooler waters when temperatures exceed 
  their tolerance. This disrupts traditional fishing grounds...

Sources: Thermal Stress and Migration | Temperature Effects on Marine Life | ...
```

### Example 2: Pollution Query

**Question:** "What are microplastics doing to the ocean?"

**Retrieved Documents:**
1. "Microplastics in the Ocean" (similarity: 0.98)
2. "Marine Pollution and Water Quality" (similarity: 0.89)
3. ... (other relevant docs)

## Integration with Frontend

In `frontend.py`, the RAG tab uses:

```python
with tab4:
    st.header("RAG-Powered Explainable AI")
    question = st.text_input("Ask a question about marine sustainability")
    
    if ask_btn and question:
        response = requests.post(f"{BASE}/explain", json={"question": question})
        answer = response.json().get("answer", "No answer found")
        st.info(answer)
```

The `/explain` endpoint in `main.py` calls:

```python
from backend import answer_with_rag

@app.post("/explain")
def explain(request: dict):
    question = request.get("question")
    answer = answer_with_rag(question)
    return {"answer": answer}
```

## Extending the Knowledge Base

### Adding More Documents

Edit `backend/rag.py` and add to `KNOWLEDGE_BASE`:

```python
KNOWLEDGE_BASE = [
    # ... existing docs ...
    {
        "id": "your_topic_001",
        "title": "Your Document Title",
        "text": "Full text of the document that will be embedded and searched..."
    }
]
```

The FAISS index is rebuilt automatically on initialization.

### Using External Documents

To load from a file instead:

```python
def load_knowledge_base_from_file(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)

KNOWLEDGE_BASE = load_knowledge_base_from_file('documents.json')
```

Format: Array of `{id, title, text}` objects.

## Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| Embedding 10k docs | ~5-10 sec | One-time, cached |
| Query embedding | <1 ms | Very fast |
| FAISS search (10k docs) | <1 ms | L2 distance search |
| Answer generation | <10 ms | String concatenation |
| **Total latency** | **<50 ms** | Per user query |

## Future Enhancements

### Phase 2: LLM Integration

Replace simple concatenation with actual generative LLM:

```python
from transformers import pipeline

qa_pipeline = pipeline("question-answering", model="deepset/roberta-base-squad2")
answer = qa_pipeline(question=query, context=retrieved_context)
```

### Phase 3: Fine-tuning

Fine-tune embeddings on marine science datasets for better domain-specific search.

### Phase 4: Multi-modal RAG

Add figures, charts, and tables as retrievable items, not just text.

### Phase 5: Conversational

Add memory to track conversation history and provide follow-up context.

## Dependencies

```bash
pip install sentence-transformers faiss-cpu
```

- `sentence-transformers`: HuggingFace wrapper for embeddings
- `faiss-cpu`: Facebook AI Similarity Search (CPU version)

**Optional GPU version:**
```bash
pip install faiss-gpu
```

## Testing

Run the FastAPI backend and test the `/explain` endpoint:

```bash
python test_api.py  # Includes RAG test
```

Or manual test:

```bash
curl -X POST http://127.0.0.1:8000/explain \
  -H "Content-Type: application/json" \
  -d '{"question": "Why is ocean temperature rising?"}'
```

## References

- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [Sentence-Transformers](https://www.sbert.net/)
- [RAG Paper](https://arxiv.org/abs/2005.11401)
