# odrzavanje-task-goal-project

The map of the **goals, projects and tasks** of the Održavanje project: building maintenance in Croatia, run together
by Buyerfy and Krunoslav Hrnjak. What the project is: [`odrzavanje-description.md`](odrzavanje-description.md).

It is built on the same form as `buyerfy/buyerfy-task-goal-project`: the hierarchy, the rules, the templates, the check
and the workflows. It started **empty on purpose**: no goal, project or task was carried over from Buyerfy.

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
odrzavanje-description.md  what the project is: the people, the data, the two halves, the work repositories
odrzavanje-goal.md         index of goals
odrzavanje-project.md      index of projects
odrzavanje-task.md         index of tasks
goals/
  _template.md             template for one goal
  G-001-<slug>.md          one file per goal
projects/
  _template.md
  P-001-<slug>.md
tasks/
  _template.md
  T-001-<slug>.md
schemas/                   approved data schemas, T-NNN-<slug>.md
scripts/
  check_structure.py       checks that files, indexes and parents agree (run before every push)
  check_registered_prs.py  checks that every merged pull request is named by a task (off until configured)
.github/workflows/         the checks above, on every pull request and push
```

## Areas

An area says which part of the work a project or task belongs to. These are the starting areas; the owners change
the list here, and nothing else depends on it.

| Area | What it covers |
|---|---|
| `knowledge-base` | the building's documents, the knowledge base and the data from them |
| `communication` | the AI chat on WhatsApp groups, e-mail, Viber and later voice |
| `finance` | offers, works done, invoices with their line items, the financial data |
| `accounting` | the simple accounting on top: the building's books and each co-owner's balance |
| `access` | who sees what: co-owners, manager, representative, council members |
| `platform` | the application, its API, hosting, security |
| `frontend` | the screens |
| `legal-gdpr` | personal data, consent, retention |
| `owner` | a step only an owner takes: a decision, an access, a signature |

## Coordination

**This repository is the only source of truth** for what the project wants to achieve, what is being done and by
whom. A chat, a branch, a note in another repository or a session's memory does not replace it: if it is not here, the
other sessions, and the other owner, cannot see it.

1. **Read in this order before you start.** [`odrzavanje-description.md`](odrzavanje-description.md), then the
   **goal** ([`odrzavanje-goal.md`](odrzavanje-goal.md)), then the **project**
   ([`odrzavanje-project.md`](odrzavanje-project.md)), then the **task** ([`odrzavanje-task.md`](odrzavanje-task.md);
   filter the table by your Area).
2. **Reserve the work before you start it.** Work with no task is not started. If the task exists as `Proposed`, set
   it to `Active`; if none exists, create it as `Active`, with its project and Area. First check that no other task
   of the same scope is already `Active`: if one is, coordinate on its issue or pull request instead of opening a
   parallel one (one area, one session).
3. **`Blocked` always has a reason.** Set the status to `Blocked` and fill **Blocked by** with what holds it: another
   task (`T-NNN`), an answer from an owner, or another area's delivery, with a link. A `Blocked` task with an empty
   **Blocked by** is an error. When the block lifts, it goes back to `Active`.
4. **Close it here.** A merged pull request makes its task `Done`; work given up is `Dropped`, with the reason in
   **What**. Nothing counts as finished until this repository says so.
5. **When this repository and another disagree, fix this one the same day.** The decision itself stays in the
   repository it concerns (`docs/decisions/`) and is linked from here.

## Rules

- **Identifiers** are `G-NNN`, `P-NNN` and `T-NNN`. A number is never reused. A number taken in an open pull request
  is taken.
- **The file name** is the identifier plus a short slug in English, for example `P-004-document-intake.md`.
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
- **No personal data here.** This repository is a map, not a database. It holds no name of a co-owner, no OIB, no
  phone number, no e-mail, no bank account, no unit's balance and no document of a building. Those live only in the
  platform, behind its roles.
- **Who writes what.** Goals, projects and tasks are all written by a pull request into `main`, by any session or
  owner. Before taking a number, fetch `main` and look at the open pull requests, because two sessions can take the
  same one. (Buyerfy lets only its TaskCrew registrar write tasks. That tool belongs to Buyerfy's backend; if the
  owners want the same here, it is a decision to record, and the gate that enforces it is a copy of
  `tasks-only-by-taskcrew.yml` in `buyerfy/buyerfy-task-goal-project`.)
- **Every merged pull request is a task.** Once the work repositories exist, set the repository variable `WORK_REPOS`
  and the secret `TASK_GATE_TOKEN` (see `.github/workflows/merged-prs-registered.yml`): a daily run then fails with the
  list of merged pull requests that no task names. Until then the job is skipped.
- **The check** `python3 scripts/check_structure.py` must end with `0 error(s)`. It runs on every pull request and
  every push to `main` (*Goals, projects and tasks agree*): a file and its index row have the same status, every
  project names a goal that exists and every task a project that exists, and names and dates are well formed.
