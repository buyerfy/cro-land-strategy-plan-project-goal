# Roles and registries

- **Date:** 2026-12-25
- **Kind:** discussion note (not a decision)

This note summarises what the owner and his assistant recorded about CRO.Land roles and professional registries, and
what was observed of the public site on the same day. Ideas here may later become Proposed goals or tasks. A decision
still goes to `docs/decisions/` in the repository concerned.

## Eight user roles

The application accepts eight roles:

| Role | Croatian |
|---|---|
| `owner` | vlasnik |
| `agent` | agent |
| `investitor` | investitor |
| `geodet` | geodet |
| `procjenitelj` | procjenitelj |
| `arhitekt` | arhitekt |
| `odvjetnik` | odvjetnik |
| `vlast` | lokalna uprava |

**Arhitekt, odvjetnik and geodet are mutually exclusive.** A person may hold other roles together; those three
professional roles cannot be combined with each other.

**Geodetski tehničar is not a role yet.**

## Five verification registries

Professional roles are checked against five registries:

| Role | Registry |
|---|---|
| `agent` | HGK |
| `arhitekt` | HKA |
| `geodet` | HKOIG |
| `odvjetnik` | HOK |
| `procjenitelj` | e-Oglasna vještaci |

**Procjenitelj is verified via the vještaci registry.** The product role is `procjenitelj`; the registry sync in the
work repository is the court-experts directory.

`owner`, `investitor` and `vlast` are not verified against these registries.

## Public site

On **2026-12-25**, `https://www.cro.land` returned **404**.

## Sources

- Work repository: [`buyerfy/www-cro-land`](https://github.com/buyerfy/www-cro-land) (roles in
  `web/app/api/user/role/route.js` and `web/components/CroLand.jsx`; registries in `docs/REGISTRI-OPERACIJE.md`).
- Product description in this repository: [`cro-land-description.md`](../cro-land-description.md).
