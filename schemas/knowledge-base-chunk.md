# KnowledgeBaseChunk schema (hybrid BM25 + vector)

**Status:** Proposed (binding search approach confirmed 2026-12-24)
**Updated:** 2026-12-24
**Related:** strategy/03-technical-module.md (binding hybrid search), G-001

## Why
Supports the binding MVP rule: hybrid BM25 + vector search in the same PostgreSQL database for the knowledge base RAG pipeline.

## Rules of the change
- One row per chunk of a Document belonging to a Building.
- Embedding and tsvector live in the same table so hybrid search needs no cross-service join.
- Always filter by BuildingId (and optionally DocumentType) before ranking.
- No personal data of co-owners stored in the chunk text if it can be avoided; role filtering happens at query time.

## 1. `KnowledgeBaseChunk`
| Column | Type | What it is | Example |
|---|---|---|---|
| ChunkId | uuid | Primary key | |
| BuildingId | uuid | The building this chunk belongs to (mandatory filter) | |
| DocumentId | uuid | Source document | |
| DocumentType | text | Type for optional filter (minutes, invoice, notice…) | "minutes" |
| ChunkText | text | The chunk content (400–600 tokens) | |
| ChunkIndex | int | Order inside the document | 3 |
| Embedding | vector(1536) | pgvector embedding (text-embedding-3-small or equivalent) | |
| Tsvector | tsvector | BM25 / full-text index (Postgres) | |
| CreatedAt | timestamptz | When the chunk was created | |

Indexes:
- HNSW or IVFFlat on Embedding (filtered by BuildingId)
- GIN on Tsvector (filtered by BuildingId)
- B-tree on (BuildingId, DocumentType)

## Hybrid search algorithm (binding for MVP)
1. **Filter** — restrict to rows where BuildingId = :buildingId (and DocumentType if supplied).
2. **Vector search** — cosine similarity on Embedding, top-k (e.g. 20).
3. **BM25 search** — ts_rank / plainto_tsquery on Tsvector, top-k (e.g. 20).
4. **Rank fusion** — Reciprocal Rank Fusion (RRF) of the two ranked lists:
   score(d) = Σ 1 / (k + rank_i(d))   (k typically 60)
5. **Take top-3** after fusion for the LLM context.
6. **Optional reranker** — only if measured precision is insufficient; not required for MVP.

Query path must enforce the role of the caller before returning any chunk text (see G-003).
