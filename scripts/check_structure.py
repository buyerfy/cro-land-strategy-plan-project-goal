#!/usr/bin/env python3
"""Check that goals, projects and tasks agree with each other and with their cro-land-* indexes.

Run from the repository root:  python3 scripts/check_structure.py
Exit code 0 = no errors (warnings are printed but do not fail), 1 = at least one error.
Standard library only, so it runs anywhere Python 3.9+ does.

archive/ is ignored. discussions/ is accepted: README.md and notes named YYYY-MM-DD-<slug>.md.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

STATUSES = {"Proposed", "Active", "Blocked", "Done", "Dropped"}

KINDS = {
    # prefix: (folder, index file, field that names the parent, parent prefix)
    "G": ("goals", "cro-land-goal.md", None, None),
    "P": ("projects", "cro-land-project.md", "Goal", "G"),
    "T": ("tasks", "cro-land-task.md", "Project", "P"),
}

DISCUSSION_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
FILE_NAME = re.compile(r"^(?P<id>[GPT]-\d{3})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
TITLE = re.compile(r"^# (?P<id>[GPT]-\d{3}) · \S")
FIELD = re.compile(r"^- \*\*(?P<name>[^*]+):\*\* ?(?P<value>.*)$")
ID_AT_START = re.compile(r"^(?P<id>[GPT]-\d{3})\b")
INDEX_ROW = re.compile(r"^\| \[(?P<id>[GPT]-\d{3})\]\((?P<path>[^)]+)\) \|")
LIST_ITEM_ID = re.compile(r"^- (?P<id>[GPT]-\d{3})\b")


@dataclass
class Item:
    id: str
    path: Path
    fields: dict[str, str] = field(default_factory=dict)
    sections: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")


def parse_item(path: Path, item_id: str) -> Item:
    item = Item(item_id, path)
    section = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            item.sections[section] = []
            continue
        if section is None:
            m = FIELD.match(line)
            if m:
                item.fields[m["name"].strip()] = m["value"].strip()
        else:
            m = LIST_ITEM_ID.match(line)
            if m:
                item.sections[section].append(m["id"])
    return item


def read_index(root: Path, index_name: str, report: Report) -> dict[str, list[tuple[str, str]]]:
    """id -> list of (link path, status) for every row of the index."""
    rows: dict[str, list[tuple[str, str]]] = {}
    status_column = None
    path = root / index_name
    if not path.exists():
        report.error(index_name, "index file is missing")
        return rows
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("| ID |"):
            status_column = cells.index("Status") if "Status" in cells else None
            continue
        m = INDEX_ROW.match(line)
        if not m:
            continue
        if status_column is None or status_column >= len(cells):
            report.error(f"{index_name}:{number}", "the table has no Status column")
            continue
        status = cells[status_column]
        rows.setdefault(m["id"], []).append((m["path"], status))
        if status not in STATUSES:
            report.error(f"{index_name}:{number}", f"{m['id']} has status '{status}', expected one of {sorted(STATUSES)}")
    return rows


def check(root: Path) -> Report:
    report = Report()
    items: dict[str, Item] = {}

    for prefix, (folder, index_name, parent_field, parent_prefix) in KINDS.items():
        directory = root / folder
        if not directory.is_dir():
            report.error(folder, "folder is missing")
            continue
        for path in sorted(directory.glob("*.md")):
            rel = f"{folder}/{path.name}"
            if path.name == "_template.md":
                continue
            m = FILE_NAME.match(path.name)
            if not m or not m["id"].startswith(prefix):
                report.error(rel, f"file name must be {prefix}-NNN-<slug>.md (lowercase English slug)")
                continue
            item_id = m["id"]
            if item_id in items:
                report.error(rel, f"{item_id} is used twice (also {items[item_id].path.relative_to(root)})")
                continue
            first_line = path.read_text(encoding="utf-8").splitlines()[:1]
            t = TITLE.match(first_line[0]) if first_line else None
            if not t:
                report.error(rel, f"first line must be '# {item_id} · <one line>'")
            elif t["id"] != item_id:
                report.error(rel, f"title says {t['id']} but the file name says {item_id}")
            item = parse_item(path, item_id)
            items[item_id] = item

            status = item.fields.get("Status")
            if status not in STATUSES:
                report.error(rel, f"Status is '{status}', expected one of {sorted(STATUSES)}")
            updated = item.fields.get("Updated")
            if updated is None:
                # fix it in the files you touch.
                report.warn(rel, "has no Updated line")
            else:
                try:
                    dt.date.fromisoformat(updated)
                except ValueError:
                    report.error(rel, f"Updated is '{updated}', expected a date YYYY-MM-DD")
            if parent_field:
                parent = ID_AT_START.match(item.fields.get(parent_field, ""))
                if not parent or not parent["id"].startswith(parent_prefix):
                    report.error(rel, f"{parent_field} must start with {parent_prefix}-NNN")

    # Parents exist, and the parent lists its children.
    for item in items.values():
        prefix = item.id[0]
        _, _, parent_field, parent_prefix = KINDS[prefix]
        if not parent_field:
            continue
        rel = str(item.path.relative_to(root))
        m = ID_AT_START.match(item.fields.get(parent_field, ""))
        if not m:
            continue
        parent = items.get(m["id"])
        if parent is None:
            report.error(rel, f"{parent_field} {m['id']} does not exist")
            continue
        listing = "Projects" if parent_prefix == "G" else "Tasks"
        if item.id not in parent.sections.get(listing, []):
            report.warn(str(parent.path.relative_to(root)), f"## {listing} does not list {item.id}")

    # Every item has exactly one index row, pointing at its file, with the same status.
    for prefix, (folder, index_name, _, _) in KINDS.items():
        rows = read_index(root, index_name, report)
        for item_id, entries in rows.items():
            if item_id not in items:
                report.error(index_name, f"row {item_id} has no file in {folder}/")
                continue
            if len(entries) > 1:
                report.error(index_name, f"{item_id} has {len(entries)} rows")
            link, status = entries[0]
            expected = f"{folder}/{items[item_id].path.name}"
            if link != expected:
                report.error(index_name, f"{item_id} links to {link}, the file is {expected}")
            file_status = items[item_id].fields.get("Status")
            if status != file_status:
                report.error(index_name, f"{item_id} is '{status}' in the index but '{file_status}' in its file")
        for item_id, item in items.items():
            if item_id.startswith(prefix) and item_id not in rows:
                report.error(index_name, f"{item_id} ({folder}/{item.path.name}) has no row")

    check_discussions(root, report)
    return report


def check_discussions(root: Path, report: Report) -> None:
    """discussions/ is optional. When present, notes are YYYY-MM-DD-<slug>.md plus README.md."""
    directory = root / "discussions"
    if not directory.exists():
        return
    if not directory.is_dir():
        report.error("discussions", "must be a folder")
        return
    for path in sorted(directory.iterdir()):
        if path.name.startswith("."):
            continue
        rel = f"discussions/{path.name}"
        if path.is_dir():
            report.error(rel, "discussions/ holds only README.md and dated notes")
            continue
        if path.name == "README.md":
            continue
        if not DISCUSSION_NAME.match(path.name):
            report.error(rel, "file name must be YYYY-MM-DD-<slug>.md (lowercase English slug)")
            continue
        try:
            dt.date.fromisoformat(path.name[:10])
        except ValueError:
            report.error(rel, f"date '{path.name[:10]}' is not a valid YYYY-MM-DD")


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    report = check(root)
    for line in report.warnings:
        print(f"warning: {line}")
    for line in report.errors:
        print(f"error: {line}")
    print(f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
