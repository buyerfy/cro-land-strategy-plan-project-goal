# Glossary: one name per concept across the CRO.Land repositories

- **Updated:** 2026-12-24

**The rules:**
- Every NEW field, table, route, screen label and document term takes the canonical name from this file.
- The same root is used for the same concept; a suffix says the form (e.g. `...Id`, `...At`, `...Text`).
- An existing name is renamed only when it is being changed anyway.
- A new row goes here first, in the same pull request as the document or field that needs it.

## Concepts first
| Concept | What it is | Identified by |
|---|---|---|
| Building | One residential building with its co-owners; the unit everything hangs on | BuildingId |
| CoOwner | A person who owns a part of a building (suvlasnik) | CoOwnerId |
| KnowledgeBase | The building's documents and what is read from them, which the AI chat answers from | KnowledgeBaseId or per Building |
| KnowledgeBaseChunk | One searchable chunk of a document (text + embedding + tsvector) | ChunkId |
| LineItem | One row of an invoice: what, how much, at what price (stavka) | LineItemId |
| Manager | Building manager (upravitelj zgrade) | ManagerId or role |
| Representative | Co-owners' representative (predstavnik suvlasnika) | RepresentativeId or role |
| Property | A real-estate unit (parcel or building) that can be monitored in the wider PropTech view | PropertyId |

## Building and people
| Canonical name | Meaning | Where it lives |
|---|---|---|
| Building | Residential building | platform data |
| CoOwner | Suvlasnik | platform, access roles |
| Manager | Upravitelj zgrade | access, documents |
| Representative | Predstavnik suvlasnika | access, finances |
| CouncilMember | Vijećnik | access |
| Property | Parcel or real-estate unit (may link to Building) | PropTech expansion |

## Knowledge and communication
| Canonical name | Meaning | Where it lives |
|---|---|---|
| KnowledgeBase | Baza znanja of building documents | knowledge-base area |
| KnowledgeBaseChunk | Chunk with Embedding and Tsvector for hybrid search | schemas/knowledge-base-chunk.md |
| Document | Any document about a building | document intake |
| DocumentType | Type of document used for optional filter | KnowledgeBaseChunk |
| ChatMessage | Message in AI chat or channels | communication |

## Finance
| Canonical name | Meaning | Where it lives |
|---|---|---|
| Offer | Offer for maintenance work | finance |
| Invoice | Invoice with line items | finance, accounting |
| LineItem | Stavka on invoice | finance |
| Payment | Payment towards building | accounting, collections |

## Synonyms to avoid
| Do not use | Use instead |
|---|---|
| zgrada (in English docs) | Building |
| suvlasnik (in English docs) | CoOwner |
| upravitelj | Manager |
| predstavnik | Representative |
| stavka | LineItem |
| baza znanja | KnowledgeBase |
| chunk | KnowledgeBaseChunk |
| čestica / parcela (in English docs) | Property |
