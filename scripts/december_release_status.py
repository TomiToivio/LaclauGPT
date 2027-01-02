#!/usr/bin/env python3
"""Generate the December 2026 release status report for issue #149.

The report is deliberately evidence-first. It reads the issue's own checkbox
state rather than inventing completion, and it checks the release artefacts that
can be observed on this machine:

* the 0.1.0 release in each of the four repositories;
* the presence and last-change date of Tomi's paper draft;
* the EP24 cleaned-country files;
* the three open KISS tracker issues.

It never edits LaclauGPT_Ideological_Contestation_Over_AI.md, never checks a box in issue #149 and never writes
credentials. The daily Hermes job uses the same script, so the chat reminder and
the repository report cannot disagree about what was measured.

Usage:
    python scripts/december_release_status.py
    python scripts/december_release_status.py --write docs/releases/december-2026-status.md
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ISSUE_REPO = "TomiToivio/LaclauGPT"
ISSUE_NUMBER = 149
DEADLINE = date(2026, 12, 31)
REPOS = {
    "LaclauGPT": Path("/mnt/workspace/LaclauGPT"),
    "Data Collection": Path("/mnt/workspace/LaclauGPT-Data-Collection"),
    "Data Analysis": Path("/mnt/workspace/LaclauGPT-Data-Analysis"),
    "Data Visualization": Path("/mnt/workspace/LaclauGPT-Data-Visualization"),
}
REPO_SLUGS = {
    "LaclauGPT": "TomiToivio/LaclauGPT",
    "Data Collection": "TomiToivio/LaclauGPT-Data-Collection",
    "Data Analysis": "TomiToivio/LaclauGPT-Data-Analysis",
    "Data Visualization": "TomiToivio/LaclauGPT-Data-Visualization",
}
KISS_ISSUES = {
    "Data Collection": (575, "TomiToivio/LaclauGPT-Data-Collection"),
    "Data Analysis": (636, "TomiToivio/LaclauGPT-Data-Analysis"),
    "Data Visualization": (410, "TomiToivio/LaclauGPT-Data-Visualization"),
}
PRIVATE = Path("/mnt/workspace/LaclauGPT-Private")


@dataclass
class Checkbox:
    section: str
    text: str
    checked: bool


@dataclass
class Release:
    repo: str
    tag: str
    prerelease: bool | None
    published_at: str
    url: str
    error: str = ""


def _run(args: list[str], *, cwd: Path | None = None, timeout: int = 30) -> str:
    if not args:
        return ""
    try:
        return subprocess.run(
            args,
            cwd=cwd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=False,
        ).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def _gh_json(args: list[str]) -> dict[str, Any]:
    output = _run(["gh", *args], timeout=45)
    if not output:
        return {}
    try:
        value = json.loads(output)
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def issue_snapshot() -> tuple[dict[str, Any], list[Checkbox]]:
    payload = _gh_json(
        [
            "issue",
            "view",
            str(ISSUE_NUMBER),
            "-R",
            ISSUE_REPO,
            "--json",
            "number,title,state,body,updatedAt,url",
        ]
    )
    body = str(payload.get("body") or "")
    checkboxes: list[Checkbox] = []
    section = "General"
    for line in body.splitlines():
        if line.startswith("#"):
            section = line.lstrip("#").strip() or section
        match = re.match(r"^\s*-\s*\[([ xX])\]\s*(.*)$", line)
        if match:
            checkboxes.append(
                Checkbox(
                    section=section,
                    text=match.group(2).strip(),
                    checked=match.group(1).lower() == "x",
                )
            )
    return payload, checkboxes


def release_snapshot(repo: str, path: Path) -> Release:
    tag = _run(
        ["git", "-C", str(path), "describe", "--tags", "--abbrev=0"]
        if path.exists()
        else []
    )
    if not tag:
        tag = "none"
    if tag != "0.1.0":
        return Release(
            repo=repo,
            tag=tag,
            prerelease=None,
            published_at="",
            url="",
            error="no 0.1.0 tag",
        )
    payload = _gh_json(
        [
            "release",
            "view",
            "0.1.0",
            "-R",
            REPO_SLUGS[repo],
            "--json",
            "tagName,name,isPrerelease,publishedAt,url",
        ]
    )
    return Release(
        repo=repo,
        tag=tag,
        prerelease=payload.get("isPrerelease"),
        published_at=str(payload.get("publishedAt") or ""),
        url=str(payload.get("url") or ""),
        error="" if payload else "release metadata unavailable",
    )


def kiss_snapshot() -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for label, (number, repo) in KISS_ISSUES.items():
        result[label] = _gh_json(
            [
                "issue",
                "view",
                str(number),
                "-R",
                repo,
                "--json",
                "number,title,state,url",
            ]
        )
    return result


def ep24_snapshot() -> dict[str, Any]:
    country_dir = PRIVATE / "analysis/ep24_reprocess/data/by_country"
    cleaned = sorted(country_dir.glob("ep24_*_cleaned.csv"))
    status_file = PRIVATE / "analysis/ep24_reprocess/codebooks/IMPLEMENTATION_STATUS.md"
    return {
        "directory": str(country_dir),
        "cleaned_country_files": len(cleaned),
        "countries": [
            path.stem.removeprefix("ep24_").removesuffix("_cleaned") for path in cleaned
        ],
        "status_file": str(status_file),
        "status_file_present": status_file.is_file(),
    }


def paper_snapshot() -> dict[str, Any]:
    path = REPOS["LaclauGPT"] / "LaclauGPT_Ideological_Contestation_Over_AI.md"
    last_commit = _run(
        [
            "git",
            "-C",
            str(REPOS["LaclauGPT"]),
            "log",
            "--follow",
            "-1",
            "--format=%cs",
            "--",
            "LaclauGPT_Ideological_Contestation_Over_AI.md",
        ]
    )
    return {
        "path": str(path),
        "present": path.is_file(),
        "bytes": path.stat().st_size if path.is_file() else 0,
        "last_commit_date": last_commit,
    }


def _days_left(today: date) -> int:
    return (DEADLINE - today).days


def _section_order(checkboxes: list[Checkbox]) -> list[str]:
    return list(dict.fromkeys(box.section for box in checkboxes))


def _release_records(releases: list[Release]) -> list[dict[str, Any]]:
    return [
        {
            "repo": item.repo,
            "tag": item.tag,
            "prerelease": item.prerelease,
            "published_at": item.published_at,
            "url": item.url,
        }
        for item in releases
    ]


def _render_header(
    issue: dict[str, Any],
    *,
    today: date,
    days: int,
    checked: int,
    total: int,
    include_timestamp: bool,
) -> list[str]:
    lines = [
        "# December 2026 release status",
        "",
    ]
    if include_timestamp:
        lines.append(
            f"> Generated {datetime.now(timezone.utc).isoformat(timespec='seconds')} from GitHub and the Laskin checkouts."
        )
    lines.extend(
        [
            "> This report measures status; it does not edit the issue, the paper or any release.",
            "",
            f"- Deadline: **{DEADLINE.isoformat()}**",
            f"- Today: **{today.isoformat()}**",
            f"- Days remaining: **{days}**",
            f"- Issue: [#{ISSUE_NUMBER}]({issue.get('url') or f'https://github.com/{ISSUE_REPO}/issues/{ISSUE_NUMBER}'}) — **{issue.get('state') or 'unknown'}**",
            f"- Checklist completion: **{checked}/{total}** ({checked / total:.0%})"
            if total
            else "- Checklist completion: no checkboxes found",
            "",
        ]
    )
    return lines


def _render_evidence(
    releases: list[Release],
    release_ok: int,
    paper: dict[str, Any],
    ep24: dict[str, Any],
    open_kiss: list[str],
) -> list[str]:
    return [
        "## Release evidence",
        "",
        "| Area | Evidence | Status |",
        "| --- | --- | --- |",
        f"| Core release tags | 0.1.0 tag in {release_ok}/{len(releases)} repositories | "
        + (
            "pre-release present; not a final year-end freeze"
            if release_ok == len(releases)
            else "incomplete"
        ),
        f"| Paper | `LaclauGPT_Ideological_Contestation_Over_AI.md` {'present' if paper['present'] else 'missing'}"
        + (
            f", last changed {paper['last_commit_date']}"
            if paper["last_commit_date"]
            else ""
        )
        + " | draft only; no submission evidence in this report |",
        f"| EP24 reprocessing | {ep24['cleaned_country_files']} cleaned country files; status note "
        + ("present" if ep24["status_file_present"] else "missing")
        + " | partial; full-country reprocessing not verified here |",
        "| Zenodo dataset deposit | no dataset-deposit evidence is probed by this report | unverified / not started |",
        f"| KISS trackers | {', '.join(open_kiss) if open_kiss else 'none open'} | open |",
        "",
        "The 0.1.0 releases are explicitly marked **pre-release**; they are not evidence that the final core scope is frozen. The paper draft is Tomi's; this report only records its existence and last commit date.",
        "",
    ]


def _render_checklist(checkboxes: list[Checkbox]) -> list[str]:
    lines = ["## Checklist", ""]
    for section in _section_order(checkboxes):
        lines.extend([f"### {section}", ""])
        for box in (item for item in checkboxes if item.section == section):
            lines.append(f"- [{'x' if box.checked else ' '}] {box.text}")
        lines.append("")
    return lines


def _render_actions() -> list[str]:
    return [
        "## Blockers and next actions",
        "",
        "- Final release gate: verify the generic AI26/EP24 path, tag and document a stable core, then freeze scope/API/schema.",
        "- Paper gate: Tomi's manuscript must be submission-ready; agents may not edit `LaclauGPT_Ideological_Contestation_Over_AI.md`.",
        "- Dataset gate: complete full-country EP24 reprocessing and verify exports before any Zenodo deposit.",
        "- Keep the issue open until the deadline work is actually ready; do not close it from a status run.",
        "",
    ]


def _render_snapshot(
    *,
    today: date,
    days: int,
    issue: dict[str, Any],
    checked: int,
    total: int,
    releases: list[Release],
    paper: dict[str, Any],
    ep24: dict[str, Any],
    open_kiss: list[str],
) -> list[str]:
    return [
        "## Machine-readable snapshot",
        "",
        "```json",
        json.dumps(
            {
                "deadline": DEADLINE.isoformat(),
                "today": today.isoformat(),
                "days_remaining": days,
                "issue": issue.get("state"),
                "checkboxes": {"checked": checked, "total": total},
                "releases": _release_records(releases),
                "paper": paper,
                "ep24": ep24,
                "kiss_open": open_kiss,
            },
            indent=2,
            sort_keys=True,
        ),
        "```",
        "",
    ]


def build_report(
    today: date | None = None, *, include_timestamp: bool = True
) -> tuple[str, dict[str, Any]]:
    today = today or date.today()
    issue, checkboxes = issue_snapshot()
    releases = [release_snapshot(name, path) for name, path in REPOS.items()]
    kiss = kiss_snapshot()
    ep24 = ep24_snapshot()
    paper = paper_snapshot()
    checked = sum(box.checked for box in checkboxes)
    total = len(checkboxes)
    days = _days_left(today)
    release_ok = sum(1 for item in releases if item.tag == "0.1.0")
    open_kiss = [label for label, data in kiss.items() if data.get("state") == "OPEN"]

    lines = _render_header(
        issue,
        today=today,
        days=days,
        checked=checked,
        total=total,
        include_timestamp=include_timestamp,
    )
    lines.extend(_render_evidence(releases, release_ok, paper, ep24, open_kiss))
    lines.extend(_render_checklist(checkboxes))
    lines.extend(_render_actions())
    lines.extend(
        _render_snapshot(
            today=today,
            days=days,
            issue=issue,
            checked=checked,
            total=total,
            releases=releases,
            paper=paper,
            ep24=ep24,
            open_kiss=open_kiss,
        )
    )
    return "\n".join(lines), {
        "days_remaining": days,
        "checked": checked,
        "total": total,
        "releases": _release_records(releases),
        "paper": paper,
        "ep24": ep24,
        "kiss_open": open_kiss,
        "issue": issue.get("state"),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", type=Path, default=None, help="write the markdown report here"
    )
    parser.add_argument(
        "--json", action="store_true", help="print only the machine-readable snapshot"
    )
    parser.add_argument(
        "--stable",
        action="store_true",
        help="omit the generation timestamp so unchanged reports do not churn",
    )
    parser.add_argument(
        "--today", type=date.fromisoformat, default=None, help="test clock override"
    )
    args = parser.parse_args(argv)
    report, snapshot = build_report(today=args.today, include_timestamp=not args.stable)
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(report, encoding="utf-8")
        print(f"wrote {args.write}")
    if args.json:
        print(json.dumps(snapshot, indent=2, default=str, sort_keys=True))
    elif not args.write:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
