# G-005 · Every document about a building gets in easily, is read correctly and lands on the right building

- **Status:** Proposed
- **Owner:** the owners (Buyerfy and Krunoslav Hrnjak)
- **Deadline:** none
- **Updated:** 2026-11-21

## Outcome
A person who holds a document about a building can hand it over in the way that is easiest for them, and it ends up in the
right place without anyone retyping it. The ways in are those of the brief: a **photo or file sent on WhatsApp or Viber**,
an **attachment sent by e-mail**, and a **web form** where a form is the better way. The platform then:
- **reads** the document (OCR for scans and photos),
- **recognises what it is** (a decision, minutes, a notice, a contract, an offer, an invoice, a plan, a letter),
- **ties it to one building** and to the people who may see it,
- **keeps the original** with who sent it and when,
- **hands it on**: an ordinary document to the knowledge base ([`G-001`](G-001-building-knowledge-base-and-ai-chat.md)),
  an offer or an invoice with its line items to the financial record ([`G-002`](G-002-building-finances-and-simple-accounting.md)).

This goal is the **way in**. What the chat answers from the documents is G-001, and what the financial record does with
an invoice is G-002.

The owner, 19 November 2026: *„cijela ta baza znanja bi se punila od raznih dokumenata"*, and, for the financial half,
*„od ponuda do izvršenih radova sa računima koje imaju osim stava kao računu i detaljnu specifikaciju"*.

## How it is measured
*A proposal for the owners to confirm or change; none of these is measured yet.*
- The share of received documents that end on the right building and the right type with no person's correction, per
  channel.
- The share of fields read correctly (an invoice's total, its line items, its date, its sender), checked against a sample a
  person has read.
- The time from the moment a document is received to the moment it can be used (in the knowledge base or in the record).
- The number of documents lost, duplicated or tied to the wrong building, which must stay at zero.
- The share of documents kept with their original, sender and time of receipt.

Read from the platform's reports, once they exist.

## Projects
*None yet.*

## Notes
The `knowledge-base` and `finance` areas of [`README.md`](../README.md#areas), and `communication` for the channels.

How a document may be received and kept is limited by [`G-003`](G-003-access-and-roles.md) (who may send for which
building, who may see it afterwards) and [`G-004`](G-004-legal-framework-and-gdpr.md) (what is kept, for how long, on what
basis).

**Not decided here, and the first questions for the owners:**
- Who may send a document for a building, and how the platform knows which building a photo on WhatsApp belongs to (the
  group, the sender, or the person is asked).
- What happens to a document the platform cannot read or classify with confidence: who looks at it, and how fast.
- Which documents are kept as originals for good (contracts, minutes) and which are only read.
- Whether the same intake takes documents from the manager in bulk, for example a building's whole archive at once.

No document, person or building is written in this repository.
