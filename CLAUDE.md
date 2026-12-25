# cro-land-strategy-plan-project-goal: guidance for Claude sessions

This repository is the map of the **goals, projects and tasks** of the CRO.Land project (building maintenance and PropTech ecosystem). It holds no code that runs anywhere. The work and its decisions live in the work repositories; this one names the work and links to it. Read [`README.md`](README.md) for the structure and the rules.

## Before you write anything

1. `git fetch origin && git log --oneline -10 origin/main`. Several sessions write here at once. Start from the latest `main`, never from an old clone.
2. Check the open pull requests. A goal, project or task number taken in an open pull request is taken.
3. Find the goal and project your work belongs to in [`croland-goal.md`](croland-goal.md) and [`croland-project.md`](croland-project.md).

## Coordination

This repository is the **only source of truth** for goals, projects and tasks.

1. **Read first, in this order:** [`croland-description.md`](croland-description.md), the goal, the project, then the task in [`croland-task.md`](croland-task.md).
2. **Reserve before you start:** set the task to `Active`, or create it as `Active`.
3. **`Blocked` has a reason.**
4. **Close it here:** `Done` after the merge, `Dropped` with the reason.

## Who writes what

Goals, projects, tasks and everything else are written by **a pull request into `main`**.

## Every change

- Copy the template. The first line is `# X-NNN · <one line>`, the file name is the identifier plus a lowercase English slug, and a number is never reused.
- Set **Updated** to today (`YYYY-MM-DD`) on every file you change.
- Change the file and its index row together, with the same status.
- Links are full URLs.
- Files are in English. An owner's words are quoted in Croatian, with their date.
- **No personal data in this repository**.
- A decision is not written here. It goes into `docs/decisions/` of the repository it concerns, and this repository links to it.

## Check before you push

```bash
python3 scripts/check_structure.py               # must end with "0 error(s)"
python3 -m unittest discover -s scripts          # tests of the check itself
```
