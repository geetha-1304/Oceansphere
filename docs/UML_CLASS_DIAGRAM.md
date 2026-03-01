# UML - Core Services (Mermaid)

Below is the UML class diagram for OceanSphere's core services. Render this file in any Markdown viewer that supports Mermaid, or open `docs/UML_CLASS_DIAGRAM.md` in VS Code with the Mermaid preview.

```mermaid
classDiagram
    class MainApp {
        +FastAPI app
        +simulate(params)
        +causal(params)
        +risk(params)
        +explain(question)
    }

    class DigitalTwin {
        +simulate(params)
    }

    class CausalAnalyzer {
        +analyze(params)
    }

    class Indexer {
        +compute_index_and_risk(params)
    }

    class RAGSystem {
        +model: SentenceTransformer
        +faiss_index
        +retrieve_documents(query, top_k)
        +generate_answer(query)
    }

    class Document {
        +id
        +title
        +text
    }

    class Frontend {
        +run()
        +show_login()
        +call_api(endpoint)
    }

    MainApp --> DigitalTwin : uses
    MainApp --> CausalAnalyzer : uses
    MainApp --> Indexer : uses
    MainApp --> RAGSystem : uses
    RAGSystem o-- Document : contains
    Frontend --> MainApp : requests

    note right of RAGSystem
      Depends on: sentence-transformers, faiss
    endnote
```
