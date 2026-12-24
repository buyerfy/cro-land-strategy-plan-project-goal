# 04 · Functional document (MVP)

**Updated** 2026-12-24 · Version 1.0 · Status: Draft

This document defines the minimal meaningful set of functions that first delivers value for CRO.Land. It sets the MVP boundary that every session must check against.

## Perspective
This document answers: what is the smallest end-to-end flow that gives a co-owner real value. It is read before starting any piece of work. It leaves the commercial path to [02](02-business-module.md), the technical cost to [03](03-technical-module.md), and later features to [05](05-feature-modules.md).

## Binding MVP priority
The one priority from the owners' notes (19–21 November 2026): co-owners can see the building's data and get answers from its own documents through the chat they already use, and can see their own standing on finances. Source: description and G-001, G-002. To be confirmed by the owner as the binding MVP priority.

## MVP scope: knowledge base + chat + basic finances end-to-end
1. A document about a building is received and lands in the knowledge base of the correct building.
2. An AI chat answers a co-owner from that building's documents only, through WhatsApp / e-mail / Viber (or the channel already in use), citing the source, and only what the role may see.
3. Basic financial records (offers, works, invoices with line items) are visible so a co-owner can see what the building spends and their own standing.
4. Access rules ensure a person sees only what their role allows.

## Functional acceptance scenarios
- Happy path: document uploaded → chat answers a question citing it → co-owner sees own balance derived from recorded invoices/payments.
- Failure: document on wrong building → must be zero (G-005).
- Failure: answer shows data the role may not see → must be zero (G-001, G-003).
- Failure: financial figure does not trace to a recorded invoice or payment → must be zero (G-002).

## MVP success measures
Observed outcomes: share of documents in knowledge base, share of chat answers that cite a document, co-owners who can read their own standing, zero unauthorised disclosures, zero untraceable figures. Not the number of features built.

## Explicitly out of MVP scope
- Voice AI and building SIM (G-006) — later.
- Maintenance marketplace and tradesperson connection (G-008) — later.
- Voting and electronic signatures (G-009) — later.
- Notice boards (G-011) — later.
- Full collections/debtor automation beyond basic visibility (G-010) — later.
- AI price estimation or advanced legal advice beyond naming sources — later.

## MVP discipline rule
Every session checks its task against this boundary (section 2, rule 9 of the master prompt). Do not design later phases in detail. If something is outside the MVP, list it under Out of MVP scope and stop.

## Open questions
- Is the binding MVP priority confirmed as knowledge-base + chat + basic finances? — Owner's answer needed; tracked in [08](08-discussion.md), Topic 3.

## Linked documents
- [01](01-strategy.md) — vision
- [05](05-feature-modules.md) — feature modules inside and outside MVP
- [G-001](../goals/G-001-building-knowledge-base-and-ai-chat.md), [G-002](../goals/G-002-building-finances-and-simple-accounting.md)

## Changelog
| Date | Version | Change |
|---|---|---|
| 2026-12-24 | 1.0 | First version |
