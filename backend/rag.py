"""
RAG (Retrieval-Augmented Generation) layer using FAISS and semantic embeddings.

This module implements:
- Document embedding using sentence-transformers
- FAISS-based semantic similarity search
- Context-aware answer generation
"""

import json
import os
import numpy as np
from pathlib import Path

# Try to import FAISS and sentence-transformers; gracefully degrade if unavailable
try:
    import faiss
    from sentence_transformers import SentenceTransformer
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False

# Sample knowledge base (can be extended)
KNOWLEDGE_BASE = [
    {
        "id": "biodiversity_001",
        "title": "Biodiversity and Ecosystem Collapse",
        "text": "Biodiversity decline is primarily driven by overfishing and pollution. Fishing pressure reduces population sizes, while pollution degrades habitats. Temperature changes also stress species adapted to specific ranges. High species diversity provides ecosystem resilience and stability."
    },
    {
        "id": "temperature_001",
        "title": "Temperature Effects on Marine Life",
        "text": "Temperature anomalies affect metabolic rates and reproductive cycles in marine organisms. A 2°C rise can reduce plankton biomass by 30%, triggering cascading effects through the food chain. Warming oceans also cause ocean acidification which affects shell-forming organisms."
    },
    {
        "id": "temperature_002",
        "title": "Thermal Stress and Migration",
        "text": "Many fish species migrate to cooler waters when temperatures exceed their tolerance. This disrupts traditional fishing grounds and affects food security for coastal communities. Species with limited migration ability face local extinction."
    },
    {
        "id": "pollution_001",
        "title": "Marine Pollution and Water Quality",
        "text": "Marine pollution includes heavy metals, microplastics, and nutrient runoff (eutrophication). These pollutants degrade water quality, reduce species fitness, and cause disease outbreaks. High pollution levels directly correlate with reduced biodiversity and ecosystem resilience."
    },
    {
        "id": "pollution_002",
        "title": "Microplastics in the Ocean",
        "text": "Microplastics are ingested by fish and marine organisms, causing GI injury and bioaccumulation. They also carry toxic chemicals and disrupt endocrine systems. Microplastic concentration is increasing exponentially in surface and deep ocean waters."
    },
    {
        "id": "fishing_001",
        "title": "Overfishing and Trophic Cascades",
        "text": "Overfishing depletes target populations and disrupts ecosystem balance. Removing apex predators or key species causes trophic cascades affecting entire food webs. For example, removing sea otters led to kelp forest collapse on the Pacific coast."
    },
    {
        "id": "fishing_002",
        "title": "Sustainable Fishing Practices",
        "text": "Sustainable fishing limits catch to allow population recovery. Marine protected areas (MPAs) show significant recovery of fish stocks and biodiversity. Ecosystem-based fisheries management considers all species interactions and habitat needs."
    },
    {
        "id": "stability_001",
        "title": "Marine Biodiversity Stability Index (MBSI)",
        "text": "The Marine Biodiversity Stability Index (MBSI) quantifies ecosystem health through multiple factors: temperature anomalies, fishing pressure, pollution levels, and species diversity. An MBSI above 70 indicates high stability; below 40 indicates critical risk."
    },
    {
        "id": "stability_002",
        "title": "Resilience and Resistance",
        "text": "Ecosystem resilience is the ability to recover from disturbance. Resistance is the ability to withstand disturbance without major change. High biodiversity increases both resilience and resistance, making ecosystems more stable against climate and human pressures."
    },
    {
        "id": "ocean_health_001",
        "title": "Ocean Health and Human Welfare",
        "text": "Healthy oceans provide food security for 3+ billion people, regulate climate, and generate economic value through fisheries and tourism. Ocean degradation threatens food and water security, particularly in developing nations that depend on marine resources."
    }
]


class RAGSystem:
    """Semantic search and answer generation using FAISS and embeddings."""
    
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        """
        Initialize the RAG system.
        
        Args:
            model_name: HuggingFace sentence-transformers model identifier
        """
        self.use_faiss = FAISS_AVAILABLE
        self.embeddings = None
        self.faiss_index = None
        self.documents = KNOWLEDGE_BASE
        self.model = None
        
        if self.use_faiss:
            try:
                self.model = SentenceTransformer(model_name)
                self._build_index()
                print(f"[SUCCESS] RAG System initialized with FAISS and {model_name}")
            except Exception as e:
                print(f"[WARNING] Could not initialize FAISS system: {e}")
                self.use_faiss = False
        else:
            print("[WARNING] FAISS or sentence-transformers not installed; falling back to keyword search")
    
    def _build_index(self):
        """Build FAISS index from knowledge base documents."""
        if not self.use_faiss or self.model is None:
            return
        
        texts = [doc["text"] for doc in self.documents]
        self.embeddings = self.model.encode(texts, convert_to_numpy=True)
        
        # Create FAISS index
        dimension = self.embeddings.shape[1]
        self.faiss_index = faiss.IndexFlatL2(dimension)
        self.faiss_index.add(self.embeddings.astype(np.float32))
    
    def retrieve_documents(self, query, top_k=3):
        """
        Retrieve top-k most relevant documents using semantic similarity.
        
        Args:
            query: User question
            top_k: Number of documents to retrieve
            
        Returns:
            List of (document, score) tuples
        """
        if self.use_faiss and self.model and self.faiss_index:
            query_embedding = self.model.encode([query], convert_to_numpy=True)
            distances, indices = self.faiss_index.search(query_embedding.astype(np.float32), top_k)
            
            results = []
            for idx, distance in zip(indices[0], distances[0]):
                if idx < len(self.documents):
                    doc = self.documents[idx]
                    # Convert L2 distance to similarity score (0-1)
                    similarity = 1 / (1 + distance)
                    results.append((doc, similarity))
            return results
        else:
            # Fallback: simple keyword matching
            query_lower = query.lower()
            matches = []
            for doc in self.documents:
                score = 0
                text_lower = (doc["text"] + " " + doc["title"]).lower()
                for word in query_lower.split():
                    if len(word) > 3 and word in text_lower:
                        score += 1
                if score > 0:
                    matches.append((doc, score / len(query_lower.split())))
            
            # Sort by score and return top-k
            return sorted(matches, key=lambda x: x[1], reverse=True)[:top_k]
    
    def generate_answer(self, query):
        """
        Generate an answer using retrieved context.
        
        Args:
            query: User question
            
        Returns:
            Generated answer with citations
        """
        retrieved_docs = self.retrieve_documents(query, top_k=3)
        
        if not retrieved_docs:
            return "I don't have information about that topic. Try asking about ocean health, biodiversity, temperature, pollution, or fishing."
        
        # Build context from retrieved documents
        context_parts = []
        citations = set()
        
        for doc, score in retrieved_docs:
            context_parts.append(f"- {doc['text']}")
            citations.add(doc['title'])
        
        context = "\n".join(context_parts)
        citations_str = " | ".join(sorted(citations))
        
        answer = f"""Based on {len(retrieved_docs)} relevant sources:\n\n{context}\n\n**Sources:** {citations_str}"""
        return answer


# Global RAG system instance
_rag_system = None


def _get_rag_system():
    """Lazy-load the RAG system."""
    global _rag_system
    if _rag_system is None:
        _rag_system = RAGSystem()
    return _rag_system


def answer_with_rag(question):
    """
    Answer a question using semantic search and RAG.
    
    Args:
        question: User's question about ocean/marine sustainability
        
    Returns:
        Evidence-based answer with sources
    """
    rag = _get_rag_system()
    return rag.generate_answer(question)
