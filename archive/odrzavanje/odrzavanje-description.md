# Održavanje: what it is

**Održavanje** is a platform for the maintenance of residential buildings in Croatia. It is being built by Buyerfy
together with Krunoslav Hrnjak, and **it will be owned by a new company, odrzavanje.hr**, which is yet to be founded (see
*Who owns it*). It gives the **co-owners** (suvlasnici) of a building one place for what concerns the building, and an
**AI chat** that answers them from the building's own documents.

It is written down from the owners' first brief of 19 November 2026 and is a **draft**: the owners correct it here,
and the goals that follow from it go into [`odrzavanje-goal.md`](odrzavanje-goal.md).

> The owner, 19 November 2026: *„suvlasnicima ćemo davati mogućnost da vide sve podatke o zgradi, sve podatke koje
> dolaze upravitelju zgrade, sve podatke koje dolaze predstavniku suvlasnika i vijećnicima"* and *„svaki AI chat
> [da] mogao posluživati WhatsApp grupe i komunicirati sa raznim pojedincima iz zgrade kroz WhatsApp, kroz e-mail,
> kroz Viber i kasnije kroz Voice AI sustav"*.

## Who owns it

> The owner, 21 November 2026: *„odrzavanje.hr će biti nova firma i ona posjeduje platformu"*

The platform is owned by a **new company, odrzavanje.hr**, not by Buyerfy, not by Krunoslav Hrnjak personally and not by
the co-owners of a building. The company is not founded yet. **Not decided yet:** who its founders and shareholders are
and in what shares, whether the co-owners of a building get any right in it (the notes of 21 November 2026 spoke of an
application "owned by the co-owners"), and who owns the data of a building. See
[`G-007`](goals/G-007-co-owner-adoption.md) and [`G-004`](goals/G-004-legal-framework-and-gdpr.md). The decision itself
goes into `docs/decisions/` of the first work repository, once there is one.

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

The platform is built as **two halves that are partly separate**. They are separate because the second one will carry
a simple accounting that a co-owner's representative can follow, and that each person can read for themselves.

### 1. Knowledge base and communication

- Every document about a building goes in: decisions, minutes, notices, contracts, plans, correspondence.
- The documents fill a **knowledge base** (the raw files and what is read from them).
- An **AI chat** answers from that knowledge base. It serves the building's **WhatsApp groups** and single people
  through **WhatsApp, e-mail, Viber** and, later, a **voice AI**.
- Everything that reaches the manager, the representative and the council members is visible to the co-owners as the
  owners decide.

### 2. Financial data and accounting

- Everything about the upkeep of a building, **from the offer to the work done**: offers, orders, the invoices with
  their **detailed line items** (not only the invoice total), and the payments.
- On top of it, a **simple accounting**: the representative follows the building's finances, and each person sees
  their own standing towards the building.

## Market and strategy

*From the owners' discussion notes of 21 November 2026. Figures and legal statements are the owners' notes, **not
checked**, and are to be confirmed (the law with a lawyer, see [`G-004`](goals/G-004-legal-framework-and-gdpr.md)).*

**Why it matters.** Adoption of the existing solutions is low (about 20%), the interests of the parties in a building
conflict (manager, representative, co-owners), and the competition is dated, in the owners' view: Lingrad slow and too
complex, Asista team poorly implemented, BND on a flat rate. A new law creates pressure to digitise, while the resistance of
managers and representatives blocks adoption. The approach below (free for co-owners, spreading from neighbour to
neighbour, income from maintenance) goes around that resistance, because it does not depend on a manager or a
representative choosing to buy.

- **The obstacle is incentive, not technology.** Existing software for buildings (the notes name Asista team, Lingrad and
  BND) stalls on a conflict of interest: managers and representatives often do not want transparency, because it is not
  in their interest. Selling to them directly is expected to fail.
- **Use is low.** About 20% of co-owners use such an application, by the notes' accounts. Older people do not use
  applications, and some co-owners have no e-mail address.
- **A different approach.** The application belongs to the **co-owners**, its basic level is **free**, and it is about
  communication and transparency. Co-owners organise themselves, and the pressure of neighbour-to-neighbour spread brings
  the representative and the manager along.
- **Voice and a building's own phone number** reach the people the application does not
  ([`G-006`](goals/G-006-voice-ai.md)). The notes propose a SIM card per building (about 3 EUR a month) with a WhatsApp or
  Viber account, joined by scanning a QR code.
- **Income comes from organising maintenance**, not from selling the software: connecting co-owners with tradespeople,
  grouping jobs by neighbourhood, a share from the tradesperson. Paid modules come later
  ([`G-008`](goals/G-008-maintenance-marketplace.md)).
- **Prices seen on the market** (notes): BND about 250 EUR a month flat; in France about 1 to 2 EUR per flat; Lingrad
  about 30,000 buildings and slow to change.
- **The market is changing.** A new law brings duties (a register of co-owners, a register of managers, agreements
  between owners), which creates pressure and also resistance. Many managers are near retirement.

### Product features discussed

| Feature | Where it sits |
|---|---|
| Collections and debtor tracking: turnover per account, who owes, reminders; shows exactly what was paid | [`G-010`](goals/G-010-collections-and-debtors.md) |
| Voting and electronic signature for decisions | [`G-009`](goals/G-009-voting-and-signatures.md) |
| AI voice assistant: a co-owner phones, speaks Croatian, reports a fault or asks about a debt; the AI writes and sends a letter in their name to the representative | [`G-006`](goals/G-006-voice-ai.md) |
| A building's own SIM with WhatsApp and Viber, joined by QR code; one-to-one and group | [`G-001`](goals/G-001-building-knowledge-base-and-ai-chat.md), [`G-007`](goals/G-007-co-owner-adoption.md) |
| A context-aware AI chat about the whole building, including Croatian law and court decisions | [`G-001`](goals/G-001-building-knowledge-base-and-ai-chat.md) |
| Import of a building by AI from the cadastre's PDFs, drafting the register for the representative | [`G-005`](goals/G-005-document-intake.md) |
| Fault reporting that connects at once to available tradespeople | [`G-008`](goals/G-008-maintenance-marketplace.md) |
| Marketplace of tradespeople, jobs grouped by neighbourhood | [`G-008`](goals/G-008-maintenance-marketplace.md) |
| Chat between co-owners (lost keys, a cat to give away): the software listens to what people already do in WhatsApp groups and does not impose task management | [`G-007`](goals/G-007-co-owner-adoption.md) |
| Notice board, physical and digital: e-ink screens in lifts updated over Wi-Fi, or a TV above the lift showing a web page; income from selling the device | [`G-011`](goals/G-011-notice-board.md) |

### Where the notes and this repository disagree

These are the owners' to settle, and none is changed silently:
- ~~This description says the platform is run by Buyerfy with Krunoslav Hrnjak, and the notes say it is owned by the
  co-owners.~~ **Settled on 21 November 2026:** the platform is owned by the new company odrzavanje.hr (see *Who owns
  it*). What is left is what rights, if any, the co-owners of a building have in it
  ([`G-007`](goals/G-007-co-owner-adoption.md)).
- [`G-003`](goals/G-003-access-and-roles.md) lets the manager and the representative see what reaches them. The notes say
  they may resist transparency. Who gives access is then a real question.
- The notes list the three signature options in two different ways (see [`G-009`](goals/G-009-voting-and-signatures.md)).

## What this repository does not hold

No building's documents, no names, OIB, phone numbers, e-mail addresses, bank accounts or balances. They live in the
platform, behind its roles (see the README, *No personal data here*).

## Work repositories

The code and the decisions live in these repositories. A task links to an issue or pull request in one of them.

| Repository | What it is | Stack |
|---|---|---|
| `buyerfy/odrzavanje-task-goal-project` | this repository: the map of goals, projects and tasks | markdown, Python check |
| *(to be created)* | the platform's backend | *(to be decided)* |
| *(to be created)* | the platform's screens | *(to be decided)* |

When a work repository is created, add it here, and to `WORK_REPOS` (see the README).

## Glossary

| Term | Meaning |
|---|---|
| Building (zgrada) | one residential building with its co-owners; the unit everything hangs on |
| Co-owner (suvlasnik) | a person who owns a part of a building |
| Knowledge base (baza znanja) | the building's documents and what is read from them, which the AI chat answers from |
| Line item (stavka) | one row of an invoice: what, how much, at what price |
