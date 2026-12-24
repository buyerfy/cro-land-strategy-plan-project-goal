"""Every merged pull request is registered as a task (README, rule "Every merged pull request is a task").

Lists the pull requests merged into the work repositories since SINCE, leaves out the last GRACE_HOURS (the task is
registered after the merge), and reports every one whose full URL no file under tasks/ names. Exit 1 when any is missing.

    TASK_GATE_TOKEN=... python3 scripts/check_registered_prs.py

Settings come from the environment: TASK_GATE_TOKEN (read-only: pull requests of the work repositories), SINCE
(YYYY-MM-DD, the day the gate started), GRACE_HOURS (default 6), REPOS (comma-separated; empty = the gate is off).
The token is read from the environment only and never printed.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

OWNER = os.environ.get("WORK_OWNER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "buyerfy"
DEFAULT_REPOS: list[str] = []   # set REPOS (repository variable WORK_REPOS) when the work repositories exist
DEFAULT_SINCE = "2026-11-19"
ROOT = Path(__file__).resolve().parent.parent
PR_URL = re.compile(r"https://github\.com/(?P<owner>[\w.-]+)/(?P<repo>[\w.-]+)/pull/(?P<number>\d+)")


def registered_urls(task_texts: list[str]) -> set[str]:
    """Every pull request URL any task file names, in one canonical form."""
    found = set()
    for text in task_texts:
        for m in PR_URL.finditer(text):
            found.add(f"https://github.com/{m['owner'].lower()}/{m['repo'].lower()}/pull/{int(m['number'])}")
    return found


def unregistered(merged: list[dict], registered: set[str], since: datetime, before: datetime) -> list[dict]:
    """The merged pull requests in [since, before) whose URL no task names, oldest first."""
    missing = []
    for pr in merged:
        at = pr["merged_at"]
        if at is None or at < since or at >= before:
            continue
        if pr["url"].lower() not in registered:
            missing.append(pr)
    return sorted(missing, key=lambda p: p["merged_at"])


def parse_time(value: str | None) -> datetime | None:
    return None if not value else datetime.fromisoformat(value.replace("Z", "+00:00"))


def merged_pulls(repo: str, token: str, since: datetime) -> list[dict]:
    """Closed pull requests of one repository, newest update first, until they are older than SINCE."""
    out, page = [], 1
    while True:
        url = (f"https://api.github.com/repos/{OWNER}/{repo}/pulls"
               f"?state=closed&sort=updated&direction=desc&per_page=100&page={page}")
        request = urllib.request.Request(url, headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        with urllib.request.urlopen(request, timeout=60) as response:
            rows = json.load(response)
        if not rows:
            return out
        for row in rows:
            out.append({
                "repo": repo,
                "number": row["number"],
                "title": row["title"],
                "base": row["base"]["ref"],
                "url": f"https://github.com/{OWNER}/{repo}/pull/{row['number']}",
                "merged_at": parse_time(row.get("merged_at")),
            })
        if parse_time(rows[-1]["updated_at"]) < since:
            return out
        page += 1


def main() -> int:
    repos = [r.strip() for r in (os.environ.get("REPOS") or ",".join(DEFAULT_REPOS)).split(",") if r.strip()]
    if not repos:
        print("REPOS is empty: no work repository is registered yet, so there is nothing to check.")
        return 0
    token = os.environ.get("TASK_GATE_TOKEN", "").strip()
    if not token:
        print("TASK_GATE_TOKEN is not set: add the read-only token as the repository secret TASK_GATE_TOKEN.")
        return 1
    since = datetime.fromisoformat(os.environ.get("SINCE") or DEFAULT_SINCE).replace(tzinfo=timezone.utc)
    grace = timedelta(hours=int(os.environ.get("GRACE_HOURS") or 6))
    before = datetime.now(timezone.utc) - grace
    texts = [p.read_text(encoding="utf-8") for p in sorted((ROOT / "tasks").glob("T-*.md"))]
    registered = registered_urls(texts)

    missing: list[dict] = []
    for repo in repos:
        missing += unregistered(merged_pulls(repo, token, since), registered, since, before)

    lines = [f"Merged since {since:%Y-%m-%d}, older than {grace.seconds // 3600 + grace.days * 24} hours, "
             f"and named by no task: {len(missing)}."]
    for pr in missing:
        lines.append(f"- {pr['url']} · {pr['merged_at']:%Y-%m-%d %H:%M} UTC · into {pr['base']} · {pr['title']}")
    report = "\n".join(lines)
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("### Every merged pull request is a task \n\n" + report + "\n")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
