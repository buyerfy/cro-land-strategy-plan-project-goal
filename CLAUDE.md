# odrzavanje-task-goal-project: guidance for Claude sessions

This repository is the map of the **goals, projects and tasks** of the Održavanje project (building maintenance,
Buyerfy with Krunoslav Hrnjak). It holds no code that runs anywhere. The work and its decisions live in the work
repositories; this one names the work and links to it. Read [`README.md`](README.md) for the structure and the rules.
The short form:

## Before you write anything

1. `git fetch origin && git log --oneline -10 origin/main`. Several sessions write here at once. Start from the latest
   `main`, never from an old clone.
2. Check the open pull requests. A goal, project or task number taken in an open pull request is taken.
3. Find the goal and project your work belongs to in [`odrzavanje-goal.md`](odrzavanje-goal.md) and
   [`odrzavanje-project.md`](odrzavanje-project.md). Add to what exists before you create something new.

## Coordination

This repository is the **only source of truth** for goals, projects and tasks. The full rules are in
[`README.md`](README.md#coordination). The short form:

1. **Read first, in this order:** [`odrzavanje-description.md`](odrzavanje-description.md), the goal, the project, then
   the task in [`odrzavanje-task.md`](odrzavanje-task.md) filtered by your Area.
2. **Reserve before you start:** set the task to `Active`, or create it as `Active`. Work with no task is not started.
   If another task of the same scope is already `Active`, coordinate there.
3. **`Blocked` has a reason:** fill **Blocked by** (a task, an answer from an owner, another area's delivery, with a
   link). A `Blocked` task with nothing in **Blocked by** is an error.
4. **Close it here:** `Done` after the merge, `Dropped` with the reason. Where this repository and another disagree,
   fix this one the same day.

## Who writes what

Goals, projects, tasks and everything else are written by **a pull request into `main`**. (Buyerfy's TaskCrew-only rule
for tasks is not in force here; see the README, *Who writes what*.)

## Every change

- Copy the template (`goals/_template.md`, `projects/_template.md`, `tasks/_template.md`). The first line is
  `# X-NNN · <one line>`, the file name is the identifier plus a lowercase English slug, and a number is never reused.
- Set **Updated** to today (`YYYY-MM-DD`) on every file you change.
- Change the file and its index row together, with the same status: `Proposed`, `Active`, `Blocked`, `Done` or
  `Dropped`. A closed item keeps its file.
- A new project goes into its goal's `## Projects` list, and a new task into its project's `## Tasks` list.
- Links are full URLs (`https://github.com/buyerfy/<repo>/pull/<n>`), never a bare `#123`.
- Files are in English. An owner's words are quoted in Croatian, with their date.
- **No personal data in this repository**: no co-owner's name, OIB, phone, e-mail, bank account or balance, and no
  building document. It is a map, not a database.
- A decision is not written here. It goes into `docs/decisions/` of the repository it concerns, and this repository
  links to it.

## Check before you push

```bash
python3 scripts/check_structure.py               # must end with "0 error(s)"
python3 -m unittest discover -s scripts          # tests of the check itself
```

The check *Goals, projects and tasks agree* runs the same on every pull request and every push to `main`. An error
means a file and its index disagree, a parent does not exist, or a name or date is malformed. A warning (a missing
**Updated** line, a parent that does not list its child) does not fail, but fix it in the files you touch.
