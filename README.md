# cro-land-strategy-plan-project-goal

The map of the **goals, projects and tasks** of the CRO.Land project: building maintenance and PropTech ecosystem in Croatia. What the project is: [`croland-description.md`](croland-description.md).

It is built on the same form as `buyerfy/buyerfy-task-goal-project`: the hierarchy, the rules, the templates, the check and the workflows.

## Hierarchy

```
Goal  (what we want to achieve, measurable)
 └── Project  (a body of work that achieves a goal)
      └── Task  (a concrete job for one area or session, with links to issues and pull requests)
```

- Every project names the goal it serves.
- Every task names its project.
- A task points to the actual work: an issue or pull request in one of the work repositories. The code and the decisions stay in those repositories. This one only links to them.

## Structure

```
README.md                  this file
CLAUDE.md                  the same rules, written for Claude sessions
croland-description.md     what the project is
croland-goal.md            index of goals
croland-project.md         index of projects
croland-task.md            index of tasks
goals/
  _template.md             template for one goal
  G-001-<slug>.md          one file per goal
projects/
  _template.md
  P-001-<slug>.md
tasks/
  _template.md
  T-001-<slug>.md
schemas/                   approved data schemas
scripts/
  check_structure.py       checks that files, indexes and parents agree
  check_registered_prs.py  checks that every merged pull request is named by a task
.github/workflows/         the checks above
```

## Areas

An area says which part of the work a project or task belongs to.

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

**This repository is the only source of truth** for what the project wants to achieve, what is being done and by whom.

1. **Read in this order before you start.** [`croland-description.md`](croland-description.md), then the **goal** ([`croland-goal.md`](croland-goal.md)), then the **project** ([`croland-project.md`](croland-project.md)), then the **task** ([`croland-task.md`](croland-task.md)).
2. **Reserve the work before you start it.** Work with no task is not started.
3. **`Blocked` always has a reason.**
4. **Close it here.** A merged pull request makes its task `Done`.
5. **When this repository and another disagree, fix this one the same day.**

## Rules

- **Identifiers** are `G-NNN`, `P-NNN` and `T-NNN`. A number is never reused.
- **The file name** is the identifier plus a short slug in English.
- **Updated** is the last day an item's file was changed (`YYYY-MM-DD`).
- **Status** is one word: `Proposed`, `Active`, `Blocked`, `Done` or `Dropped`.
- **Each index file** has a table with one row per item.
- **Links** to work are full URLs.
- **Language:** the files are in English. An owner's words may be quoted in Croatian.
- **No personal data here.**
- **Every merged pull request is a task.**
- **The check** `python3 scripts/check_structure.py` must end with `0 error(s)`.
