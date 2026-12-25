# cro-land-strategy-plan-project-goal: guidance for Claude sessions

This repository is the map of the **goals, projects and tasks** of **CRO.Land**, a Croatian real-estate platform. It
holds no code that runs anywhere. The work and its decisions live in the work repository
[`buyerfy/www-cro-land`](https://github.com/buyerfy/www-cro-land); this one names the work and links to it. Read
[`README.md`](README.md) for the structure and the rules. Archived Održavanje files under `archive/` are not CRO.Land.
The short form:

## Before you write anything

1. `git fetch origin && git log --oneline -10 origin/claude/hopeful-galileo-luewrc`. Several sessions write here at
   once. Start from the latest default branch (`claude/hopeful-galileo-luewrc`), never from an old clone.
2. Check the open pull requests. A goal, project or task number taken in an open pull request is taken.
3. Find the goal and project your work belongs to in [`cro-land-goal.md`](cro-land-goal.md) and
   [`cro-land-project.md`](cro-land-project.md). Add to what exists before you create something new.

## Coordination

This repository is the **only source of truth** for goals, projects and tasks. The full rules are in
[`README.md`](README.md#coordination). Ideas start in [`discussions/`](discussions/README.md). The short form:

1. **Read first, in this order:** [`cro-land-description.md`](cro-land-description.md), the goal, the project, then
   the task in [`cro-land-task.md`](cro-land-task.md) filtered by your Area.
2. **Reserve before you start:** set the task to `Active`, or create it as `Active`. Work with no task is not started.
   If another task of the same scope is already `Active`, coordinate there.
3. **`Blocked` has a reason:** fill **Blocked by** (a task, an answer from the owner, another area's delivery, with a
   link). A `Blocked` task with nothing in **Blocked by** is an error.
4. **Close it here:** `Done` after the merge, `Dropped` with the reason. Where this repository and another disagree,
   fix this one the same day.

## Who writes what

Goals, projects, tasks and everything else are written by **a pull request into the default branch**
(`claude/hopeful-galileo-luewrc`).

## Every change

- Copy the template (`goals/_template.md`, `projects/_template.md`, `tasks/_template.md`). The first line is
  `# X-NNN · <one line>`, the file name is the identifier plus a lowercase English slug, and a number is never reused.
- Set **Updated** to today (`YYYY-MM-DD`) on every file you change.
- Change the file and its index row together, with the same status: `Proposed`, `Active`, `Blocked`, `Done` or
  `Dropped`. A closed item keeps its file.
- A new project goes into its goal's `## Projects` list, and a new task into its project's `## Tasks` list.
- Links are full URLs (`https://github.com/buyerfy/<repo>/pull/<n>`), never a bare `#123`.
- Files are in English. An owner's words are quoted in Croatian, with their date.
- **No personal data in this repository**: no person's name used as data, no OIB, phone, e-mail, bank account, parcel
  ownership or named registry extract. It is a map, not a database.
- A decision is not written here. It goes into `docs/decisions/` of the repository it concerns, and this repository
  links to it.
- A discussion note is `discussions/YYYY-MM-DD-<slug>.md`. It is not a goal, a task or a decision.

## Check before you push

```bash
python3 scripts/check_structure.py               # must end with "0 error(s)"
python3 -m unittest discover -s scripts          # tests of the check itself
```

The check *Goals, projects and tasks agree* runs the same on every pull request and every push to the default branch.
An error means a file and its index disagree, a parent does not exist, or a name or date is malformed. A warning (a
missing **Updated** line, a parent that does not list its child) does not fail, but fix it in the files you touch.
The check ignores `archive/` and accepts `discussions/`.
