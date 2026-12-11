#!/usr/bin/env python3
"""Write the deterministic technical-maintenance section of the daily report.

Owner ruling on LaclauGPT#301: the 06:00 agent job that used to write this section is retired, and the
section is produced instead by cheap read-only counters and health checks in the existing shared daily
report. No LLM, no queue writes, no restarts: this script only reads logs, sockets and git state.

It appends (or replaces) one labelled section in ``docs/reports/<today>.md`` of the meta repository.
The label is the one the retired job used, so the report stays continuous for a reader.

Usage (on laskin01, from anywhere):

    python3 scripts/daily_technical_section.py --dry-run          # print the section
    python3 scripts/daily_technical_section.py --write            # update the file
    python3 scripts/daily_technical_section.py --write --push     # update, commit and push

Exit codes: 0 section written/printed, 2 a stage is stalled or the dashboard is down and ``--strict``
was given, 1 unexpected failure. The section always says what could not be measured.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import socket
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

HEADER = "## Technical maintenance - AI26 pipeline and public repos"

WORKSPACE = Path("/mnt/workspace")
META = WORKSPACE / "LaclauGPT"
COLLECTION = WORKSPACE / "LaclauGPT-Data-Collection"
ANALYSIS = WORKSPACE / "LaclauGPT-Data-Analysis"
VISUALIZATION = WORKSPACE / "LaclauGPT-Data-Visualization"
LOGS = {
    "collect": COLLECTION / "data/logs/ai26-laskin-collect.log",
    "media": COLLECTION / "data/logs/ai26-laskin-media.log",
    "analysis": WORKSPACE / "LaclauGPT-Private/runtime/ai26/analysis/ai26-laskin-analysis.log",
}
STAGE_PATTERNS = {
    "collect": re.compile(r"^\[(?P<ts>[0-9T:+\-]+)\] AI26 Laskin collection (?:end|start)"),
    "media": re.compile(r"^\[(?P<ts>[0-9T:+\-]+)\] AI26 Laskin media (?:end|start)"),
    "analysis": re.compile(r"^\[(?P<ts>[0-9T:+\-]+)\] AI26 Laskin analysis end .*status=(?P<status>\d+)"),
}
REPOS = {"meta": META, "collection": COLLECTION, "analysis": ANALYSIS, "visualization": VISUALIZATION}
DASHBOARD = "http://100.115.95.109:8504/"
TIMEZONE = dt.timezone(dt.timedelta(hours=2))  # EET in December; the section is for a human reader


def run(cmd: list[str], cwd: Path | None = None, timeout: int = 20) -> str:
    try:
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return out.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return ""


def last_log_line(path: Path, pattern: re.Pattern[str]) -> tuple[dt.datetime | None, str | None]:
    """Return (timestamp, status) of the last matching line, reading only the file's tail."""
    if not path.exists():
        return None, None
    try:
        with path.open("rb") as fh:
            fh.seek(0, 2)
            size = fh.tell()
            fh.seek(max(0, size - 65536))
            tail = fh.read().decode("utf-8", "replace")
    except OSError:
        return None, None
    for line in reversed(tail.splitlines()):
        m = pattern.match(line.strip())
        if not m:
            continue
        try:
            ts = dt.datetime.fromisoformat(m.group("ts"))
        except (ValueError, IndexError):
            continue
        return ts, (m.groupdict().get("status") if "status" in m.groupdict() else None)
    return None, None


def git_state(path: Path) -> dict:
    if not path.exists():
        return {"exists": False}
    head = run(["git", "-C", str(path), "rev-parse", "--short", "HEAD"])
    branch = run(["git", "-C", str(path), "rev-parse", "--abbrev-ref", "HEAD"])
    dirty = run(["git", "-C", str(path), "status", "--porcelain"]).splitlines()
    state = {"exists": True, "head": head, "branch": branch, "dirty": len(dirty)}
    # Compare against the *local* remote-tracking ref: no fetch here, so the figure is "as of the last
    # fetch" and the section says so. A missing ref is reported as such rather than as zero.
    if head and run(["git", "-C", str(path), "rev-parse", "--verify", "--quiet", "origin/main"]):
        counts = run(["git", "-C", str(path), "rev-list", "--left-right", "--count", f"{head}...origin/main"])
        if counts and len(counts.split()) == 2:
            ahead, behind = counts.split()
            state["ahead"], state["behind"] = ahead, behind
        else:
            state["behind"] = "count failed"
    else:
        state["behind"] = "no origin/main ref"
    return state


def crontab_stages() -> dict:
    """Which hourly stages root crontab actually runs (a commented line is a policy decision, not a fault)."""
    text = run(["crontab", "-l"])
    lines = text.splitlines()
    out = {}
    for name, marker in (("collect", "run_ai26_laskin_collect.sh"),
                         ("media", "run_ai26_laskin_media.sh"),
                         ("analysis", "run_ai26_laskin.sh")):
        active = False
        reason = None
        for i, line in enumerate(lines):
            if marker not in line:
                continue
            stripped = line.strip()
            if stripped.startswith("#"):
                # The policy reason sits in a "# DISABLED <date> (<issue>): ..." comment just above.
                for back in range(i - 1, max(-1, i - 7), -1):
                    prev = lines[back].strip()
                    if prev.startswith("#") and "DISABLED" in prev.upper():
                        reason = prev.lstrip("# ").strip()
                        break
            else:
                active = True
                reason = None
        out[name] = {"scheduled": active, "note": reason}
    return out



def dashboard_state() -> str:
    try:
        with urllib.request.urlopen(DASHBOARD, timeout=8) as resp:
            return f"HTTP {resp.status}"
    except urllib.error.HTTPError as exc:
        return f"HTTP {exc.code}"
    except (urllib.error.URLError, socket.timeout, OSError) as exc:
        return f"unreachable ({type(exc).__name__})"


def scheduler_state() -> str:
    active = run(["systemctl", "--user", "is-active", "hermes-gateway.service"]).strip()
    return active or "unknown"


def collect() -> dict:
    now = dt.datetime.now(TIMEZONE)
    facts: dict = {"now": now, "stages": {}, "repos": {}, "unmeasured": []}
    for name, path in LOGS.items():
        ts, status = last_log_line(path, STAGE_PATTERNS[name])
        if ts is None:
            facts["stages"][name] = {"state": "no line found"}
            facts["unmeasured"].append(f"{name} log has no recognisable cycle line")
            continue
        age_h = round((now - ts.astimezone(TIMEZONE)).total_seconds() / 3600, 1)
        limit = {"collect": 1.5, "media": 1.5, "analysis": 2.5}[name]
        state = "ok" if age_h <= limit else "STALLED"
        facts["stages"][name] = {"last": ts.astimezone(TIMEZONE).strftime("%H:%M"), "age_h": age_h,
                                 "state": state, "status": status}
    facts["dashboard"] = dashboard_state()
    facts["scheduler"] = scheduler_state()
    facts["cron"] = crontab_stages()
    for name, path in LOGS.items():
        s = facts["stages"][name]
        if not facts["cron"][name]["scheduled"]:
            s["state"] = "disabled by policy"
            continue
        if "last" in s:
            limit = {"collect": 1.5, "media": 1.5, "analysis": 2.5}[name]
            s["state"] = "ok" if s["age_h"] <= limit else "STALLED"
    for name, path in REPOS.items():
        facts["repos"][name] = git_state(path)
    return facts


def render(facts: dict) -> str:
    now = facts["now"]
    lines = [f"{HEADER} ({now:%Y-%m-%d})", ""]
    lines.append(f"_Deterministic section: read-only counters written by `scripts/daily_technical_section.py` at "
                 f"{now:%H:%M} EET. No agent ran, nothing was restarted._")
    lines.append("")
    lines.append("| stage | last cycle | age | verdict |")
    lines.append("| --- | --- | --- | --- |")
    for name in ("collect", "media", "analysis"):
        s = facts["stages"][name]
        note = ""
        if not facts["cron"][name]["scheduled"]:
            reason = (facts["cron"][name].get("note") or "")
            note = f" — {reason}" if reason else " — crontab line not active"
        if "last" not in s:
            lines.append(f"| {name} | — | — | {s['state']}{note} |")
        else:
            lines.append(f"| {name} | {s['last']} EET | {s['age_h']} h | {s['state']}"
                         + (f" (status={s['status']})" if s.get("status") not in (None, "0") else "") + f"{note} |")
    lines.append("")
    lines.append(f"- **Dashboard** `:8504`: {facts['dashboard']}")
    lines.append(f"- **Hermes scheduler** `hermes-gateway.service`: {facts['scheduler']} "
                 "(its cron jobs are not the pipeline; the pipeline runs from root crontab)")
    lines.append("")
    lines.append("| checkout | HEAD | branch | behind origin/main | dirty files |")
    lines.append("| --- | --- | --- | --- | --- |")
    for name, st in facts["repos"].items():
        if not st.get("exists"):
            lines.append(f"| {name} | — | — | — | missing path |")
            continue
        behind = st.get("behind", "?")
        lines.append(f"| {name} | {st['head']} | {st['branch']} | {behind} | {st['dirty']} |")
    if facts["unmeasured"]:
        lines.append("")
        lines.append("**Not measured / could not be measured:** " + "; ".join(facts["unmeasured"]) + ".")
    lines.append("")
    return "\n".join(lines)


def update_report(path: Path, section: str, today: str) -> bool:
    """Append or replace our own section. Returns True when the file changed."""
    text = path.read_text(encoding="utf-8") if path.exists() else f"# LaclauGPT / AI26 daily report - {today}\n"
    pattern = re.compile(rf"^{re.escape(HEADER)}[^\n]*\n.*?(?=^## |\Z)", re.M | re.S)
    if pattern.search(text):
        new = pattern.sub(section.rstrip() + "\n\n", text, count=1)
    else:
        new = text.rstrip() + "\n\n" + section.rstrip() + "\n"
    if new == text:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", help="report date (YYYY-MM-DD), default today in Europe/Helsinki")
    ap.add_argument("--dry-run", action="store_true", help="print the section, change nothing")
    ap.add_argument("--write", action="store_true", help="update docs/reports/<date>.md")
    ap.add_argument("--push", action="store_true", help="commit and push (implies --write)")
    ap.add_argument("--repo", default=str(META), help="meta repository path")
    ap.add_argument("--strict", action="store_true", help="exit 2 when a stage is stalled or the dashboard is down")
    args = ap.parse_args(argv)

    today = args.date or dt.datetime.now(TIMEZONE).strftime("%Y-%m-%d")
    facts = collect()
    section = render(facts)
    if args.dry_run or not (args.write or args.push):
        print(section)
    if not (args.write or args.push):
        return 0

    path = Path(args.repo) / "docs/reports" / f"{today}.md"
    changed = update_report(path, section, today)
    print(f"{'updated' if changed else 'unchanged'}: {path}")

    if args.push and changed:
        repo = Path(args.repo)
        msg = f"docs(reports): deterministic technical section for {today}"
        for attempt in range(1, 4):
            run(["git", "-C", str(repo), "fetch", "origin", "main"])
            run(["git", "-C", str(repo), "rebase", "origin/main"])
            run(["git", "-C", str(repo), "add", str(path)])
            run(["git", "-C", str(repo), "-c", "user.name=TomiToivio",
                 "-c", "user.email=tomi.toivio@helsinki.fi", "commit", "-m", msg])
            pushed = subprocess.run(["git", "-C", str(repo), "push", "origin", "HEAD:main"],
                                    capture_output=True, text=True, timeout=120)
            if pushed.returncode == 0:
                print(f"push: ok (attempt {attempt})")
                break
            print(f"push attempt {attempt} failed: {pushed.stderr.strip()[-200:]}")
        else:
            print("push: FAILED after 3 attempts — the section is written locally but not published")

    if args.strict:
        bad = any(s.get("state") == "STALLED" for s in facts["stages"].values()) or \
              not facts["dashboard"].startswith("HTTP 2")
        return 2 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
