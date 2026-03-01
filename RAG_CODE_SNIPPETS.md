# RAG System - Code Snippets and Examples

## Quick Start

### 1. Basic Usage

```python
from backend.rag import answer_with_rag

question = "Why is biodiversity important?"
answer = answer_with_rag(question)
print(answer)
```

**Output:**
```
Based on 3 relevant sources:

- Biodiversity decline is primarily driven by overfishing and pollution...
- High species diversity provides ecosystem resilience and stability...

Sources: Biodiversity and Ecosystem Collapse | Ocean Health and Human Welfare | ...
```

### 2. Using the RAG System Directly

```python
from backend.rag import RAGSystem

# Initialize (first time loads ~22MB model)
rag = RAGSystem(model_name="all-MiniLM-L6-v2")

# Retrieve documents for a query
docs = rag.retrieve_documents("microplastics pollution ocean", top_k=3)
for doc, score in docs:
    print(f"{doc['title']}: {score:.2f}")

# Generate answer
answer = rag.generate_answer("How do microplastics affect fish?")
print(answer)
```

### 3. Adding Custom Documents

```python
from backend.rag import RAGSystem, KNOWLEDGE_BASE

# Add new document
new_doc = {
    "id": "custom_001",
    "title": "Custom Topic",
    "text": "Full text about your custom topic..."
}

KNOWLEDGE_BASE.append(new_doc)

# Reinitialize to rebuild index
rag = RAGSystem()
answer = rag.generate_answer("Your query about custom topic")
```

### 4. FastAPI Integration

```python
from fastapi import FastAPI
from backend.rag import answer_with_rag

app = FastAPI()

@app.post("/explain")
def explain_endpoint(request: dict):
    """Answer a question using RAG."""
    question = request.get("question", "")
    if not question:
        return {"answer": "Please provide a question.", "error": True}
    
    try:
        answer = answer_with_rag(question)
        return {"answer": answer, "error": False}
    except Exception as e:
        return {"answer": f"Error: {str(e)}", "error": True}
```

### 5. Streamlit Integration

```python
import streamlit as st
import requests

BASE = "http://localhost:8000"

st.title("RAG Q&A")

question = st.text_input("Ask about marine sustainability:")

if st.button("Ask"):
    response = requests.post(f"{BASE}/explain", json={"question": question})
    result = response.json()
    
    if result.get("error"):
        st.error(result["answer"])
    else:
        st.success("Answer retrieved!")
        st.info(result["answer"])
```

## Advanced Examples

### Custom Embedding Model

```python
from backend.rag import RAGSystem

# Use a different sentence-transformer model
rag = RAGSystem(model_name="all-mpnet-base-v2")  # Better but slower
answer = rag.generate_answer("Your question")
```

Available models:
- `all-MiniLM-L6-v2` (fast, 22MB) - **Default**
- `all-MiniLM-L12-v2` (fast, 33MB)
- `all-mpnet-base-v2` (slow, 438MB, better quality)

### Batch Processing

```python
from backend.rag import answer_with_rag

questions = [
    "Why is ocean temperature rising?",
    "What are microplastics?",
    "How does overfishing affect ecosystems?"
]

answers = [answer_with_rag(q) for q in questions]
```

### Document Filtering

```python
from backend.rag import RAGSystem

rag = RAGSystem()

# Get only high-confidence matches
docs = rag.retrieve_documents("temperature", top_k=5)
high_confidence = [(d, s) for d, s in docs if s > 0.85]

print(f"Found {len(high_confidence)} high-confidence matches")
```

### Caching Answers

```python
from backend.rag import answer_with_rag
from functools import lru_cache

@lru_cache(maxsize=100)
def cached_rag(question):
    """Cache answers to reduce latency on repeated queries."""
    return answer_with_rag(question)

# First call: 50ms (with embedding)
answer1 = cached_rag("Why are oceans warming?")

# Second call: <1ms (cached)
answer2 = cached_rag("Why are oceans warming?")
```

## Performance Optimization

### Lazy Loading

The RAG system is lazily loaded on first use:

```python
# No initialization cost
from backend.rag import answer_with_rag

# First call: ~5 seconds (model download + initialization)
answer = answer_with_rag("Your question")

# Subsequent calls: <50ms
```

### Batch Answer Generation

```python
from backend.rag import _get_rag_system

rag = _get_rag_system()  # Get singleton

questions = ["Q1", "Q2", "Q3"]

# Pre-generate answers to warm up
answers = [rag.generate_answer(q) for q in questions]
```

### Memory-Efficient Retrieval

```python
# For large knowledge bases, reduce top_k
docs = rag.retrieve_documents(query, top_k=1)  # Only retrieve 1 doc

# Or use faiss-gpu for faster search (install separately)
```

## Error Handling

```python
from backend.rag import answer_with_rag

try:
    answer = answer_with_rag("Your question")
    if "I don't have information" in answer:
        print("Outside knowledge base")
    else:
        print("Answer found:", answer)
except ImportError:
    print("FAISS not installed: using keyword fallback")
except Exception as e:
    print(f"Error: {e}")
```

## Testing

### Unit Test Example

```python
from backend.rag import RAGSystem

def test_rag_retrieval():
    rag = RAGSystem()
    
    # Test retrieval
    docs = rag.retrieve_documents("biodiversity", top_k=3)
    assert len(docs) > 0, "No documents retrieved"
    assert docs[0][1] > 0.5, "Low similarity score"
    
    print("✓ Retrieval test passed")

def test_rag_answer():
    answer = answer_with_rag("What is biodiversity?")
    assert answer, "Empty answer"
    assert "Based on" in answer, "Invalid answer format"
    assert "Sources:" in answer, "Missing citations"
    
    print("✓ Answer test passed")

if __name__ == "__main__":
    test_rag_retrieval()
    test_rag_answer()
```

## Comparison: Keyword vs Semantic Search

### Query: "Why do fish leave warming waters?"

**Keyword Matching (Old):**
- Searches for exact words: "fish", "leave", "warming", "waters"
- Might miss relevant docs about "migration" and "temperature stress"
- Result: Low recall ❌

**Semantic Search (New):**
- Understands meaning: question is about temperature-driven migration
- Finds docs about "Thermal Stress and Migration", "Temperature Effects"
- Result: High recall ✅

## Fallback Behavior

If FAISS is not available:

```python
from backend.rag import answer_with_rag

# System automatically falls back to keyword matching
# No error, just reduced quality
answer = answer_with_rag("Your question")  # Still works!
```

Checks and logs:
```
⚠ FAISS or sentence-transformers not installed; falling back to keyword search
```

## Production Considerations

### 1. Pre-load Model

```python
# In your app initialization
from backend.rag import _get_rag_system

# Warm up the RAG system on startup
_get_rag_system()
print("RAG system ready!")
```

### 2. Monitor Latency

```python
import time
from backend.rag import answer_with_rag

start = time.time()
answer = answer_with_rag("Your question")
latency = (time.time() - start) * 1000

print(f"RAG latency: {latency:.1f}ms")  # Should be <100ms
```

### 3. Handle Long Queries

```python
from backend.rag import answer_with_rag

# Truncate very long questions
question = "Your very long question..."[:500]  # Max 500 chars
answer = answer_with_rag(question)
```

## Next Steps

1. **Extend Knowledge Base** - Add more documents for your domain
2. **Fine-tune Model** - Train on domain-specific text for better embeddings
3. **Add LLM** - Replace string concat with actual generative LLM
4. **Persistent Storage** - Save FAISS index to disk for faster startup
5. **Analytics** - Track which queries are asked and how often
