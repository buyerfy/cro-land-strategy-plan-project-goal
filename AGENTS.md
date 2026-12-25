# Guidance for coding agents

This file is for any coding agent working in this repository (Cursor, cloud agents, and others).

The rules are the same as for Claude sessions. Read and follow [`CLAUDE.md`](CLAUDE.md). The structure, the areas and
the full coordination rules are in [`README.md`](README.md). What CRO.Land is:
[`cro-land-description.md`](cro-land-description.md).

Before you push:

```bash
python3 scripts/check_structure.py               # must end with "0 error(s)"
python3 -m unittest discover -s scripts
```
