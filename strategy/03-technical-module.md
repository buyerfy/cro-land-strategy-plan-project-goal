# 03 · Technical module

**Updated** 2026-12-24 · Version 1.0 · Status: Draft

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
None confirmed yet. Release order to be decided. Decisions about code live in the code repository's docs/decisions/; this repository only links to them.

## Target architecture and ownership
Existing: planning repository. Planned: backend and frontend (status Planned). Who owns which data: platform owns building data behind roles; this repository holds no personal data.

## Interfaces and storage boundaries
Who owns which data and which system may write it — to be defined with access rules (G-003).

## Infrastructure and variable cost ledger
| Cost item | Provider / resource | Cost model | Current baseline |
|---|---|---|---|
| Hosting | {{HOSTING}} | to be measured | to be measured |
| AI inference (chat, voice, document reading) | to be decided | usage-based | to be measured |
| Building SIM / phone number | ~3 EUR/month in notes | per building | to be measured |
| Notice board hardware | to be measured | per device | to be measured |

## Open questions
- When to bring in the external architecture advisor — tracked in [08](08-discussion.md), Topic 2.
- Hosting and stack — Owner's answer needed.

## Linked documents
- [04](04-functional-mvp.md) — MVP boundary that constrains technical depth
- [G-001](../goals/G-001-building-knowledge-base-and-ai-chat.md) — knowledge base and chat

## Changelog
| Date | Version | Change |
|---|---|---|
| 2026-12-24 | 1.0 | First version |
