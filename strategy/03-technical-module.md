# 03 · Technical module

**Updated** 2026-12-24 · Version 1.3 · Status: Draft

This document holds strategic thinking about technology and its cost for CRO.Land. It names repositories, servers, databases, costs and architectural rules. Secrets never enter the repository.

## Perspective
This document answers: what technology we use, how much it costs, and which architectural rules bind. It is read by anyone making technical decisions. It leaves the functional MVP to [04](04-functional-mvp.md) and commercial model to [02](02-business-module.md).

## Guiding technical principles
Cost-conscious choices at the start (do not take the most expensive resources while the direction is unclear). External software architecture advisor at some point (when is Topic 2 in [08](08-discussion.md)). Hosting: {{HOSTING}} — not decided yet. No premature microservice splits.

## Software setup and repositories
| Repository | Role | Stack | Detail |
|---|---|---|---|
| cro-land-strategy-plan-project-goal | this planning repository | markdown + Python checks | existing |
| croland-backend | platform backend (to be created) | not decided yet | Planned |
| croland-frontend | platform screens (to be created) | not decided yet | Planned |

## Servers, databases and environments
Names only, per environment (staging / production). Secrets stay in the hosting settings. Not decided yet — to be added when chosen.

## Binding architectural rules and decisions
1. **Hybrid search for knowledge base (RAG).** Vector similarity (pgvector) + BM25 full-text search in the same PostgreSQL database. Filter by BuildingId and DocumentType before search. Rank fusion (e.g. Reciprocal Rank Fusion) of the two result sets. Reranker optional and only if precision requires it.
   - **Confirmed by the owner, 2026-12-24:** „potvrđujem hybrid BM25 + vector kao obvezujući za MVP“.
   - Detailed algorithm and schema: [schemas/knowledge-base-chunk.md](../schemas/knowledge-base-chunk.md).
2. **AI cost discipline.** Default to a cheap model (GPT-4o mini or Claude Haiku 5.5). Prompt caching, short context (top-3 chunks), answer caching by (BuildingId + normalised question), and hybrid routing (cheap model for simple questions). See AI cost model below.
3. Release order and further decisions: to be decided. Decisions about code live in the code repository's docs/decisions/; this repository only links to them.

## Target architecture and ownership
Existing: planning repository. Planned: backend and frontend (status Planned). Who owns which data: platform owns building data behind roles; this repository holds no personal data.

**RAG pipeline (binding for MVP):**
- Document intake → parse → chunk (400–600 tokens) → embed (text-embedding-3-small or equivalent) + store BM25 index (Postgres tsvector).
- Query: embed question + BM25 on same BuildingId filter → fuse ranks (RRF) → top-3 chunks → LLM with short system prompt + citations → cache answer.
- Schema and exact steps: [schemas/knowledge-base-chunk.md](../schemas/knowledge-base-chunk.md).

## Interfaces and storage boundaries
Who owns which data and which system may write it — to be defined with access rules (G-003).

## Infrastructure and variable cost ledger
| Cost item | Provider / resource | Cost model | Current baseline |
|---|---|---|---|
| Hosting | {{HOSTING}} | to be measured | to be measured |
| AI chat (RAG) | GPT-4o mini / Haiku | ~$0.0005–0.001 per answer (optimised ~$0.0002–0.0004) | to be measured |
| Document embeddings | text-embedding-3-small | ~$0.02 / 1M tokens (one-time per document) | to be measured |
| AI total per building | — | 0.05–0.40 € / month (illustrative, after optimisations) | to be measured |
| Building SIM / phone number | ~3 EUR/month in notes | per building | to be measured |
| Notice board hardware | to be measured | per device | to be measured |

### AI / RAG cost model (illustrative, 2026-12-24 prices)
Typical answer: 2 500–4 000 input tokens + 300–500 output tokens.
- GPT-4o mini ($0.15 / $0.60 per 1M): ~$0.0006–0.0012 per answer.
- After hybrid search (smaller context), prompt caching, answer caching and routing: target **$0.0002–0.0004** per answer.
- Per building (200–400 answers/month): **0.05–0.20 €** after optimisations. SIM remains the larger fixed cost.
All figures are illustrative; measure in staging.

## Open questions
- When to bring in the external architecture advisor — tracked in [08](08-discussion.md), Topic 2.
- Hosting and stack — Owner's answer needed.

## Linked documents
- [04](04-functional-mvp.md) — MVP boundary that constrains technical depth
- [G-001](../goals/G-001-building-knowledge-base-and-ai-chat.md) — knowledge base and chat
- [schemas/knowledge-base-chunk.md](../schemas/knowledge-base-chunk.md) — hybrid search schema and algorithm

## Changelog
| Date | Version | Change |
|---|---|---|
| 2026-12-24 | 1.0 | First version |
| 2026-12-24 | 1.1 | Added hybrid BM25 + vector search proposal, AI cost model and optimisations |
| 2026-12-24 | 1.2 | Owner confirmed hybrid BM25 + vector as binding for MVP |
| 2026-12-24 | 1.3 | Added detailed hybrid search algorithm and KnowledgeBaseChunk schema |
