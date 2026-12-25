# CRO.Land: what it is

**CRO.Land** (also written **cro.Land**) is a Croatian real-estate platform. It connects the cadastre, the land
registry, spatial plans and AI so that the people who deal with a parcel or a property can see the same official
facts, each from the view of their role. The product tagline in the application is the end of information asymmetry:
one trusted third party for a transaction, a parcel and every stakeholder.

The running application and its decisions live in the work repository
[`buyerfy/www-cro-land`](https://github.com/buyerfy/www-cro-land). This file describes the product from that
repository's README, `web/README.md`, `docs/` and the role and registry code. It is a **draft** for the owner to
correct. Goals that follow from it go into [`cro-land-goal.md`](cro-land-goal.md).

The public hosts named in the work repository are `www.cro.land`, `cro.land` and `api.cro.land`. On 25 December 2026
`https://www.cro.land` returned **404**. See
[`discussions/2026-12-25-roles-and-registries.md`](discussions/2026-12-25-roles-and-registries.md).

## Who takes part

The application has **eight user roles**. A signed-in person picks one or more of them and names one as primary.
The codes below are the ones the API accepts (`web/app/api/user/role/route.js`).

| Role | Croatian | English | What the product offers that role |
|---|---|---|---|
| `owner` | vlasnik | owner | 24/7 watch of publicly visible changes on their parcels, with alerts for pending entries, foreclosures and fraud |
| `agent` | agent | real-estate agent | realised transaction prices, not only asking prices, and early signals such as appraisals and inheritances |
| `investitor` | investitor | investor | alerts when a watched parcel enters a building zone or changes its KIG/KIS ratios |
| `geodet` | geodet | surveyor | official GIS and cadastral layers, geometry and break points in HTRS96/TM |
| `procjenitelj` | procjenitelj | appraiser | AVM valuations on contracted prices, with micro-location factors |
| `arhitekt` | arhitekt | architect | instant reading of local plans (height, KIS, land use) and a concept massing proposal |
| `odvjetnik` | odvjetnik | lawyer | detection of mortgages, dispute notes and alienation bans, and a Case Pack file |
| `vlast` | lokalna uprava | local government | monthly satellite monitoring and detection of illegal construction |

**Arhitekt, odvjetnik and geodet are mutually exclusive.** Selecting one of those three drops the other two from the
selection. The other roles may be combined. **Geodetski tehničar is not a role yet.**

`owner`, `investitor` and `vlast` are not verified against a professional registry. The professional roles are.

## Professional registries

Five registries are synced into the application and used to verify a professional role. The operational guide is
[`docs/REGISTRI-OPERACIJE.md`](https://github.com/buyerfy/www-cro-land/blob/main/docs/REGISTRI-OPERACIJE.md) in the
work repository.

| Role in the product | Registry | Source named in the work repository |
|---|---|---|
| `agent` | HGK | directory of real-estate agents |
| `arhitekt` | HKA | directory of architects |
| `geodet` | HKOIG | directory of surveyors |
| `odvjetnik` | HOK | directory of lawyers |
| `procjenitelj` | e-Oglasna vještaci | directory of court experts |

**Procjenitelj is verified via the vještaci registry.** In the work repository the gated role code for that directory
is `vjestak`; the user-facing role is `procjenitelj`.

On login, a gated role is checked by name against the cached directory. One match verifies the person. No match, or
several people with the same surname, asks for a correction (and, when names collide, a registry number) within 24
hours. If the role is still unconfirmed after that, the account is set back to `owner`. An empty directory leaves the
role pending and does not gate it. Directories sync monthly; an admin can also trigger a sync.

## What the application does

The work repository started as a Claude Design handoff of a multi-screen web app (parcel check, buildability, concept
floor plan, visualisations, AI assistants, saved properties, pricing, document review). The implementation is a
**Next.js App Router** project in `web/`: the screens and the `/api` routes in one origin.

Among the live pieces:

- Parcel lookup against the official DGU / Uređena zemlja INSPIRE cadastral WFS, by parcel number and cadastral
  municipality or from a map pick.
- Spatial-plan questions (KIG, KIS, height, setbacks) and three AI assistants (plans, survey, property listings).
- Saved properties, orders, document-review requests, and pricing plans.
- Instant UI language switching: Croatian (default), English, German, Slovenian, Italian.
- Google sign-in and an email session; an `/admin` board for registry health and sync.

Some result cards (market-value and plan estimates), image generation and card payments are still representative or
stubbed behind `/api` routes. The site is marked `noindex`.

The product copy describes four data layers: cadastre and land registry; GIS and spatial plans; a trigger system for
changes; and AI with delivery on a dashboard or WhatsApp. Official sources named there include OSS, ISPU and the land
registry.

## Hosting

Production hosting, as documented in the work repository: one Netlify site for the Next.js app and `/api`, with
Netlify Blobs for persistence. Cloudflare sits in front of `www.cro.land` and the apex as CDN and protection. DNS for
the zone stays on Cloudflare. Details: `docs/HOSTING-NETLIFY.md` in the work repository.

## What this repository does not hold

No person's name, OIB, phone number, e-mail, bank account, parcel ownership, or professional-registry extract of a
named person. Those live in the platform, behind its roles. This repository is a map, not a database.

## Work repositories

The code and the decisions live in these repositories. A task links to an issue or pull request in one of them.

| Repository | What it is | Stack |
|---|---|---|
| [`buyerfy/cro-land-strategy-plan-project-goal`](https://github.com/buyerfy/cro-land-strategy-plan-project-goal) | this repository: the map of goals, projects and tasks | markdown, Python check |
| [`buyerfy/www-cro-land`](https://github.com/buyerfy/www-cro-land) | the CRO.Land application: screens, API, registries, hosting config | Next.js, Netlify, Cloudflare |

When another work repository is created, add it here, and to `WORK_REPOS` (see the README).

## Glossary

| Term | Meaning |
|---|---|
| Parcel (čestica) | a cadastral parcel; the unit most checks hang on |
| Cadastre (katastar) | the official parcel register and map |
| Land registry (zemljišna knjiga, ZK) | ownership, encumbrances, pending entries |
| Spatial plan (prostorni plan) | the plan that sets land use, KIG, KIS, height and related rules |
| KIG | site coverage ratio: building footprint over parcel area |
| KIS | floor-area ratio: total gross floor area over parcel area |
| HGK | Croatian Chamber of Economy; source of the agent directory |
| HKA | Croatian Chamber of Architects |
| HKOIG | Croatian Chamber of Chartered Geodetic Engineers |
| HOK | Croatian Bar Association |
| e-Oglasna vještaci | the court-experts directory used to verify a procjenitelj |
