# 02 · Business module

**Updated** 2026-12-24 · Version 1.1 · Status: Draft

This document looks at CRO.Land from the point of view of money. It describes the path to charging, what is charged now vs free long-term, and monetisation. It summarises rather than duplicates the feature and MVP documents.

## Perspective
This document answers: how does the business earn, what is free and why, and how each module reaches revenue. It is read by anyone thinking about commercial model. It leaves the vision to [01](01-strategy.md), technology costs to [03](03-technical-module.md), the exact MVP features to [04](04-functional-mvp.md).

## Core business principle
Every delivered feature must have recognisable value: either it can be charged for directly, or it is free and leads to monetisation in the long term.

## Proposed business model: AI exclusive acquisition (free valuation)
**Idea (proposed 2026-12-24).** Use AI agents (written or voice) to contact property owners (houses, apartments, land) and offer a free valuation that can be updated over time, on the condition that they sign a long-term exclusive representation agreement now. When they later decide to sell, the sale goes through us.

**Legal basis (Zakon o posredovanju u prometu nekretnina, NN 69/2026, na snazi od 7. srpnja 2026., čl. 18.):**
- Isključivo posredovanje je dopušteno: nalogodavac se može izričito obvezati da za taj posao neće angažirati nijednog drugog posrednika.
- Obveza mora biti izričito ugovorena; posrednik mora posebno upozoriti na značenje i posljedice.
- Ako vlasnik za vrijeme trajanja isključivog ugovora proda preko drugog posrednika, duguje isključivom posredniku ugovorenu naknadu (ili stvarne troškove).
- Ugovor je pisan, na određeno vrijeme (default 12 mjeseci ako nije drugačije ugovoreno).

**Važno:** Zakon ne zabranjuje višestruko neisključivo posredovanje. Ekskluziva nije obavezna — to je strateški alat koji treba aktivno zaključati. Oglašavanje bez pisanog ugovora je zabranjeno, što dodatno povećava vrijednost rane ekskluzive.

**Operativni loop:**
1. AI agent (pismeno ili voice) kontaktira vlasnika.
2. Nudi besplatnu procjenu (AVM na stvarnim transakcijama + GIS/prostornim podacima) koju se može periodčki obnoviti.
3. Uvjet: potpis dugoročnog ugovora o isključivom posredovanju (s jasnim upozorenjem prema čl. 18.).
4. Isti RAG pipeline generira personaliziranu procjenu i objašnjenja.
5. Kad se vlasnik odluči za prodaju → prodaja isključivo kroz nas.

Ovo je predloženi model. Ne mijenja postojeći free-for-co-owners princip za zgrade dok ga vlasnik ne potvrdi kao dio šireg ekosustava.

## Revenue lines
- Organising maintenance (connecting co-owners with tradespeople, grouping jobs by neighbourhood, share from the tradesperson) — commercial test: share of income from organised maintenance, jobs where co-owners saw offers and platform share before deciding.
- Exclusive representation commissions on property sales (proposed AI acquisition model above).
- Later paid modules — to be measured.
- Hardware (notice boards) — to be measured.

No invented prices. All figures from owners' notes are marked as such and to be confirmed.

## Module-by-module path to revenue
| Module / offer | Commercial status | Charged now vs free long-term | Source |
|---|---|---|---|
| Knowledge base + AI chat for co-owners | MVP candidate | Free for co-owners long-term; leads to adoption and maintenance organisation | description, G-001, G-007 |
| Finances and simple accounting | MVP candidate | Free for co-owners; value for representative | G-002 |
| Free valuation + exclusive representation | Proposed | Free valuation now; commission later on sale | this document, čl. 18. NN 69/2026 |
| Maintenance marketplace | Later | Income from organised maintenance | G-008 |
| Voice AI / building SIM | Later | Free access channel; cost of SIM ~3 EUR/month in notes | G-006 |
| Notice board hardware | Later | Income from selling device | G-011 |

## Monetisation model
Who pays: primarily the tradespeople / organised maintenance (share) and, in the proposed expansion, commission on exclusive property sales. Co-owners pay nothing for the basic level. Trigger: when a job is organised through the platform or when an exclusive-represented property is sold. Free long-term for co-owners because adoption depends on it being free and not depending on manager/representative buy-in.

## Unit economics and pricing discipline
Contribution = contracted fees earned − attributable delivery costs. No list prices until measured. Pass-through money (if any) tracked separately. Costs of free level per co-owner to be measured (see G-007). Cost of free valuations (RAG + contact) to be measured against expected future commissions.

## Open questions
- Exact pricing and share from tradespeople — Owner's answer needed; to be measured.
- Whether any module is charged to co-owners or buildings — tracked in [08](08-discussion.md) if needed.
- Confirm AI exclusive acquisition model and typical contract duration — Owner's answer needed.

## Linked documents
- [01](01-strategy.md) — vision and free-for-co-owners commitment
- [03](03-technical-module.md) — hybrid RAG (reusable for valuations)
- [04](04-functional-mvp.md) — MVP modules
- [G-008](../goals/G-008-maintenance-marketplace.md) — marketplace goal

## Changelog
| Date | Version | Change |
|---|---|---|
| 2026-12-24 | 1.0 | First version |
| 2026-12-24 | 1.1 | Added proposed AI exclusive acquisition model (free valuation + isključivo posredovanje, čl. 18. NN 69/2026) |
