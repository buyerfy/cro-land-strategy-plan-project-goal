# 05 · Feature modules

**Updated** 2026-12-24 · Version 1.0 · Status: Draft

This document describes self-contained functional units, each carrying the owner's domain knowledge. Features outside the MVP are listed but not designed in detail.

## Perspective
This document answers: what are the concrete features, why they must work this way, and what is a real-life example. It is read by anyone specifying a feature. It leaves the MVP boundary to [04](04-functional-mvp.md) and priorities to [06](06-tasks-overview.md).

## 1. Knowledge base and AI chat from building documents

- **Idea.** Every document about a building goes into a knowledge base; an AI chat answers co-owners from it through the channels they already use, citing sources and respecting roles.
- **What happens.** Document arrives (email, upload, etc.) → intake records it on the correct building → knowledge base is updated → co-owner asks in WhatsApp/e-mail/Viber → AI answers only from that building's documents, only what the role may see, naming the source.
- **Why it must be so.** Co-owners need transparency without depending on the manager or representative choosing to buy software. Existing solutions have low adoption because of incentive conflicts — probably 70 % based on owners' notes of 21 November 2026, to be confirmed.
- **Real-life example.** Owner's real-life example: to be added.
- **Links.** G-001, G-005, [04](04-functional-mvp.md)

---

## 2. Basic finances and own standing

- **Idea.** Offers, works done, invoices with detailed line items, and payments are recorded so a co-owner can see what the building spends and what they themselves owe or are owed.
- **What happens.** Invoice with line items is recorded → simple accounting shows building books and each co-owner's balance → co-owner can read their own standing; representative can follow.
- **Why it must be so.** Transparency of money is a core pain point; figures must trace to recorded documents — probably 80 %, legal review needed for accounting accuracy.
- **Real-life example.** Owner's real-life example: to be added.
- **Links.** G-002, [04](04-functional-mvp.md)

---

## 3. Document intake

- **Idea.** Every document gets in easily, is read correctly and lands on the right building.
- **What happens.** Document arrives via channel → AI or rules extract type and building → confirmed or corrected → stored with original, sender and time.
- **Why it must be so.** Wrong building or lost document destroys trust — must be zero errors of that kind.
- **Real-life example.** Owner's real-life example: to be added. Illustrative: import from cadastre PDFs for the register.
- **Links.** G-005

---

## 4. Access and roles

- **Idea.** Every person sees exactly what their role allows, and it can be proven.
- **What happens.** Role is verified per channel → data categories have explicit rules → access grants/removals are recorded → unauthorised view is zero.
- **Why it must be so.** Personal data and building finances require strict control — GDPR and building law — probably 90 %, lawyer review needed (G-004).
- **Real-life example.** Owner's real-life example: to be added.
- **Links.** G-003, G-004

---

## Later features (out of MVP)
See [04](04-functional-mvp.md) out-of-scope list: voice AI, marketplace, voting/signatures, notice board, full collections. Details not designed here.

## Open questions
- Real-life examples from the owners — Owner's answer needed for each feature.
- Confirmation of legal statements — lawyer review.

## Linked documents
- [04](04-functional-mvp.md) — which features are in MVP
- goals/ G-001 to G-011

## Changelog
| Date | Version | Change |
|---|---|---|
| 2026-12-24 | 1.0 | First version |
