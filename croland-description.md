# CRO.Land: what it is

**CRO.Land** is a platform for the maintenance of residential buildings in Croatia and a broader PropTech ecosystem. It gives the **co-owners** (suvlasnici) of a building one place for what concerns the building, and an **AI chat** that answers them from the building's own documents. It will be owned by a new company.

It is written down from the owners' first brief of 19 November 2026 and is a **draft**.

> The owner, 19 November 2026: *„suvlasnicima ćemo davati mogućnost da vide sve podatke o zgradi, sve podatke koje dolaze upravitelju zgrade, sve podatke koje dolaze predstavniku suvlasnika i vijećnicima"* and *„svaki AI chat [da] mogao posluživati WhatsApp grupe i komunicirati sa raznim pojedincima iz zgrade kroz WhatsApp, kroz e-mail, kroz Viber i kasnije kroz Voice AI sustav"*.

## Who owns it

The platform is owned by a **new company**, not by Buyerfy personally and not by the co-owners of a building. The company is not founded yet. **Not decided yet:** who its founders and shareholders are and in what shares, whether the co-owners of a building get any right in it, and who owns the data of a building. See [`G-007`](goals/G-007-co-owner-adoption.md) and [`G-004`](goals/G-004-legal-framework-and-gdpr.md).

## Who takes part

| Role | Croatian | What they need |
|---|---|---|
| Co-owner | suvlasnik | the building's data; their own balance towards the building |
| Building manager | upravitelj zgrade | receives and sends the building's data; is the source of many documents |
| Co-owners' representative | predstavnik suvlasnika | follows the building's finances and works for all co-owners |
| Council member | vijećnik | the same view as the representative, for the body they sit in |
| The owners of this project | | the platform's operators |

*Who sees what is its own area (`access`) and is decided by the owners, not here.*

## The two halves

The platform is built as **two halves that are partly separate**.

### 1. Knowledge base and communication

- Every document about a building goes in: decisions, minutes, notices, contracts, plans, correspondence.
- The documents fill a **knowledge base**.
- An **AI chat** answers from that knowledge base through **WhatsApp, e-mail, Viber** and, later, a **voice AI**.
- Everything that reaches the manager, the representative and the council members is visible to the co-owners as the owners decide.

### 2. Financial data and accounting

- Everything about the upkeep of a building, **from the offer to the work done**: offers, orders, the invoices with their **detailed line items**, and the payments.
- On top of it, a **simple accounting**: the representative follows the building's finances, and each person sees their own standing towards the building.

## Market and strategy

*From the owners' discussion notes of 21 November 2026. Figures and legal statements are the owners' notes, **not checked**, and are to be confirmed.*

**Why it matters.** Adoption of the existing solutions is low (about 20%), the interests of the parties in a building conflict, and the competition is dated. The approach (free for co-owners, spreading from neighbour to neighbour, income from maintenance) goes around that resistance.

- **The obstacle is incentive, not technology.**
- **Use is low.** About 20% of co-owners use such an application, by the notes' accounts.
- **A different approach.** The basic level is **free**, and it is about communication and transparency.
- **Income comes from organising maintenance**, not from selling the software.

## What this repository does not hold

No building's documents, no names, OIB, phone numbers, e-mail addresses, bank accounts or balances. They live in the platform, behind its roles.

## Glossary

| Term | Meaning |
|---|---|
| Building (zgrada) | one residential building with its co-owners; the unit everything hangs on |
| Co-owner (suvlasnik) | a person who owns a part of a building |
| Knowledge base (baza znanja) | the building's documents and what is read from them, which the AI chat answers from |
| Line item (stavka) | one row of an invoice: what, how much, at what price |
