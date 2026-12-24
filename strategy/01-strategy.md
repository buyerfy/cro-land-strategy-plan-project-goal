# 01 · Strategy

**Updated** 2026-12-24 · Version 1.1 · Status: Draft

This document holds the vision, mission and strategic direction of CRO.Land from the most general perspective. It summarises and links the other strategy documents instead of duplicating them. It is based on the owners' notes of 19 and 21 November 2026 recorded in the description, plus the PropTech ecosystem pitch analysed on 2026-12-24.

## Perspective
This document answers: what is the story of CRO.Land, who it serves, and in which direction it develops. It is read by anyone joining the project. It leaves the money view to [02](02-business-module.md), the technology and cost to [03](03-technical-module.md), the MVP boundary to [04](04-functional-mvp.md), concrete features to [05](05-feature-modules.md), priorities to [06](06-tasks-overview.md), phases to [07](07-projects-phases.md) and open disagreements to [08](08-discussion.md).

## Vision and mission
**Vision.** Give co-owners of residential buildings in Croatia one place for the building's data, documents and finances, and an AI chat that answers them from the building's own knowledge base through the channels they already use (WhatsApp, e-mail, Viber, later voice).

**Individualised AI communication and filter.** The AI recognises the pain point of each stakeholder and explains how their problem is solved from their own perspective. Each role receives only the information relevant to that role.

Stakeholders (core): CoOwner (suvlasnik), Manager (upravitelj zgrade), Representative (predstavnik suvlasnika), CouncilMember (vijećnik), tradesperson, platform operator.

## Proposed expansion: PropTech ecosystem (from cro.Land pitch, 2026-12-24)
The pitch describes a broader PropTech platform that ends information asymmetry by connecting cadastre (ZK), spatial plans (GUP/PPUO/KIG/KIS) and AI for eight roles: property owner, real-estate agent, investor, lawyer, architect, surveyor, appraiser, and local government.

**Alignment with existing strategy (keeps MVP focused):**
- Core remains the building knowledge base + hybrid RAG chat for co-owners (binding hybrid BM25 + vector, top-3 chunks, role filter).
- The same RAG pipeline and KnowledgeBaseChunk schema serve both building documents and later official-register explanations (ZK extracts, spatial-plan rules).
- Tech engine from the pitch (Ingestion → Change Detection & Risk Scoring → RAG AI Explanation → WhatsApp/Dashboard delivery) reuses the existing multi-channel delivery and answer caching.
- Free owner monitoring of public changes (plombe, ovrhe, etc.) can feed the same flywheel while the building MVP stays free for co-owners.

**Phased proposal (does not expand MVP):**
1. **Now (MVP):** Building knowledge base + AI chat + basic finances for co-owners (G-001, G-002, G-003). Hybrid search binding.
2. **Next:** Public cadastre/spatial change monitoring for property owners (especially diaspora) with WhatsApp alerts + RAG explanations from legal knowledge base. Same chunk schema and RRF.
3. **Later:** Tools for the other six professional roles (agents, investors, lawyers…) that consume the same enriched data and RAG layer. Monetisation via professional packages, not co-owner fees.

**New concepts for glossary (to be added when confirmed):** Property/Parcel (linked to Building when applicable), CadastreEntry, SpatialPlan, ChangeEvent, RiskScore.

This expansion is proposed only. It does not change the binding MVP priority or the confirmed hybrid search rule until the owner confirms.

## Direction of development
Near-term commercial priority: free for co-owners, adoption by neighbour-to-neighbour spread, income from organising maintenance (not from selling software to managers). Data and architecture discipline: knowledge base and access rules first. Second Brain: once the repository is filled across all eight documents, the AI proposes coding prompts from the recorded knowledge.

## Open strategic choice
- **Strategy-first:** define a pure top-down strategy first and derive modules and priorities from it.
- **Problems-first:** start from concrete operational and commercial problems (low adoption, incentive conflict, need for transparency) and derive the strategy from them.
Tracked as Topic 1 in [08](08-discussion.md).

## Strategic commitments
| ID | Commitment | Where elaborated |
|---|---|---|
| D01 | Platform owned by the new company (odrzavanje.hr / CRO.Land) | description, G-007 |
| D02 | Basic level free for co-owners | description, [02](02-business-module.md) |

Only commitments the owner has confirmed (from notes). Others stay open.

## Strategic decision filter
What does the co-owner gain even when the manager or representative does not cooperate?

## Stakeholder value
| Stakeholder | Value proposition | Evidence of value |
|---|---|---|
| CoOwner | Sees building data and gets answers from own documents; own balance visible | documents in knowledge base, chat answers citing documents, own standing readable |
| Representative | Follows building finances simply | share of works recorded with line items |
| Manager | Receives and sends data; may resist transparency | to be measured |

## Open questions
- Strategy-first vs problems-first — tracked in [08](08-discussion.md), Topic 1.
- Exact ownership shares of the new company — Owner's answer needed.
- Rights of co-owners in the company — Owner's answer needed (see G-007).
- Confirm PropTech ecosystem expansion and its phase relative to building MVP — Owner's answer needed.

## Linked documents
- [02](02-business-module.md) — money view
- [03](03-technical-module.md) — hybrid RAG and cost model
- [04](04-functional-mvp.md) — MVP boundary
- [description](../odrzavanje-description.md) — current description (to be aligned to CRO.Land)

## Changelog
| Date | Version | Change |
|---|---|---|
| 2026-12-24 | 1.0 | First version |
| 2026-12-24 | 1.1 | Added PropTech ecosystem proposal (aligned with existing RAG, hybrid search and building MVP) |
