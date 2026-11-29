# Architecture
```mermaid
flowchart TD
 A[Founder input] --> B[FastAPI validation]
 B --> C[Local RAG knowledge]
 C --> D[LangGraph shared state]
 D --> E[Idea validation]
 E --> F[Market research]
 F --> G[Competitor analysis]
 G --> H[Business model]
 H --> I[Financial planning]
 I --> J[Investor pitch]
 J --> K[Draft report, SWOT, Canvas]
 K --> L{Human approval}
 L -->|Approve| M[PDF export]
 L -->|Reject| N[Rejected]
 M --> O[SQLite history]
```
