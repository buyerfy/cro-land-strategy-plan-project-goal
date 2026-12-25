# cro-land-strategy-plan-project-goal

The map of the **goals, projects and tasks** of **CRO.Land**, a Croatian real-estate platform. What the product is:
[`cro-land-description.md`](cro-land-description.md). The application code is in
[`buyerfy/www-cro-land`](https://github.com/buyerfy/www-cro-land).

It is built on the same form as the earlier planning repositories: the hierarchy, the rules, the templates, the check
and the workflows. Archived Održavanje material from the repository this one was copied from lives in
[`archive/`](archive/README.md) and is not CRO.Land. This map started **empty on purpose**: no Održavanje goal,
project or task is a CRO.Land item.

The default branch of this repository is `claude/hopeful-galileo-luewrc`.

## Hierarchy

```
Goal  (what we want to achieve, measurable)
 └── Project  (a body of work that achieves a goal)
      └── Task  (a concrete job for one area or session, with links to issues and pull requests)
```

- Every project names the goal it serves.
- Every task names its project.
- A task points to the actual work: an issue or pull request in one of the work repositories. The code and the
  decisions stay in those repositories. This one only links to them.

## Structure

```
README.md                  this file
CLAUDE.md                  the same rules, written for Claude sessions
AGENTS.md                  the same rules, for any coding agent (Cursor, cloud agents)
cro-land-description.md    what CRO.Land is: the roles, the registries, the work repositories
cro-land-goal.md           index of goals
cro-land-project.md        index of projects
cro-land-task.md           index of tasks
goals/
  _template.md             template for one goal
  G-001-<slug>.md          one file per goal
projects/
  _template.md
  P-001-<slug>.md
tasks/
  _template.md
  T-001-<slug>.md
discussions/               dated notes of the owner's discussions; ideas start here
archive/                   archived Održavanje material, not CRO.Land
schemas/                   approved data schemas, T-NNN-<slug>.md
scripts/
  check_structure.py       checks that files, indexes and parents agree (run before every push)
  check_registered_prs.py  checks that every merged pull request is named by a task (off until configured)
.github/workflows/         the checks above, on every pull request and push
```

## Areas

An area says which part of the work a project or task belongs to. These are the starting areas; the owner changes
the list here, and nothing else depends on it.

| Area | What it covers |
|---|---|
| `cadastre` | parcels, cadastral municipalities, maps, land-registry facts |
| `spatial-plans` | land use, KIG/KIS, height, buildability, concept layouts |
| `listings` | properties, market prices, saved portfolios, listing checks |
| `roles` | the eight user roles, onboarding, who sees which home screen |
| `registries` | HGK, HKA, HKOIG, HOK, e-Oglasna vještaci, verification and sync |
| `ai` | the assistants, explanations of plans and registries, document review |
| `communication` | alerts, WhatsApp and other channels named in the product |
| `access` | sign-in, sessions, admin, what a role may do |
| `platform` | the application, its API, hosting, security |
| `frontend` | the screens |
| `legal-gdpr` | personal data, consent, retention |
| `owner` | a step only an owner takes: a decision, an access, a signature |

## Coordination

**This repository is the only source of truth** for what CRO.Land wants to achieve, what is being done and by
whom. A chat, a branch, a note in another repository or a session's memory does not replace it: if it is not here, the
other sessions, and the owner, cannot see it.

Ideas start in [`discussions/`](discussions/README.md). When an idea is ready, it becomes a `Proposed` goal, project
or task here. A decision still goes to `docs/decisions/` in the repository concerned.

1. **Read in this order before you start.** [`cro-land-description.md`](cro-land-description.md), then the
   **goal** ([`cro-land-goal.md`](cro-land-goal.md)), then the **project**
   ([`cro-land-project.md`](cro-land-project.md)), then the **task** ([`cro-land-task.md`](cro-land-task.md);
   filter the table by your Area). Also read any discussion note the work rests on.
2. **Reserve the work before you start it.** Work with no task is not started. If the task exists as `Proposed`, set
   it to `Active`; if none exists, create it as `Active`, with its project and Area. First check that no other task
   of the same scope is already `Active`: if one is, coordinate on its issue or pull request instead of opening a
   parallel one (one area, one session).
3. **`Blocked` always has a reason.** Set the status to `Blocked` and fill **Blocked by** with what holds it: another
   task (`T-NNN`), an answer from the owner, or another area's delivery, with a link. A `Blocked` task with an empty
   **Blocked by** is an error. When the block lifts, it goes back to `Active`.
4. **Close it here.** A merged pull request makes its task `Done`; work given up is `Dropped`, with the reason in
   **What**. Nothing counts as finished until this repository says so.
5. **When this repository and another disagree, fix this one the same day.** The decision itself stays in the
   repository it concerns (`docs/decisions/`) and is linked from here.

## Rules

- **Identifiers** are `G-NNN`, `P-NNN` and `T-NNN`. A number is never reused. A number taken in an open pull request
  is taken.
- **The file name** is the identifier plus a short slug in English, for example `P-004-registry-sync.md`.
- **Updated** is the last day an item's file was changed (`YYYY-MM-DD`). Several sessions write here at once, so it is
  how a reader tells a fresh item from a forgotten one.
- **An owner's word** that an item rests on is quoted in its own section, with its date.
- **Status** is one word: `Proposed`, `Active`, `Blocked`, `Done` or `Dropped`. A closed item keeps its file.
- **Each index file** has a table with one row per item. The detail lives in the item's own file. A file and its row
  change together, with the same status.
- **Links** to work are full URLs (`https://github.com/buyerfy/<repo>/pull/<n>`), never a bare `#123`.
- **Language:** the files are in English. An owner's words may be quoted in Croatian.
- **The decision** behind an item lives in the repository it concerns (`docs/decisions/`). Here we only link to it.
- **Approved schemas** are shown in `schemas/` (`T-NNN-<slug>.md`, named after the task they belong to).
- **No personal data here.** This repository is a map, not a database. It holds no person's name used as data, no OIB,
  no phone number, no e-mail, no bank account, no parcel ownership and no extract of a professional registry for a
  named person. Those live only in the platform, behind its roles.
- **Who writes what.** Goals, projects and tasks are all written by a pull request into the default branch
  (`claude/hopeful-galileo-luewrc`), by any session or the owner. Before taking a number, fetch the default branch and
  look at the open pull requests, because two sessions can take the same one.
- **Every merged pull request is a task.** Once the work repositories are registered, set the repository variable
  `WORK_REPOS` (for example `www-cro-land`) and the secret `TASK_GATE_TOKEN` (see
  `.github/workflows/merged-prs-registered.yml`): a daily run then fails with the list of merged pull requests that no
  task names. Until then the job is skipped.
- **The check** `python3 scripts/check_structure.py` must end with `0 error(s)`. It runs on every pull request and
  every push to the default branch (*Goals, projects and tasks agree*): a file and its index row have the same status,
  every project names a goal that exists and every task a project that exists, and names and dates are well formed.
  The check ignores `archive/` and accepts `discussions/`.
