#!/usr/bin/env python3
"""Independent AI26 stage watchdog: checkout, freshness and operator alert.

Issue #152. Read-only by default. It does not fetch, checkout, reset, deploy,
invoke a stage, or write canonical data. It checks the two production
checkouts, the collection health file and the analysis log, and can notify an
operator through an existing Hermes delivery target.

The watchdog deliberately reports fixed reason codes rather than paths or log
contents. Unknown, unavailable and stale are distinct. A collection checkout
that is merely behind origin/main is not by itself a failure, but a
schema-affecting drift is, because the existing runtime guard will fail closed
on the next tick.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SCHEMA_AFFECTING_PREFIXES = (
    "src/laclaugpt_data_collection/canonical",
    "src/laclaugpt_data_collection/models",
    "src/laclaugpt_data_collection/analysis_schema_compat",
    "schemas/",
)
SCHEMA_FILENAME_HINTS = ("canonical", "model", "schema")
ANALYSIS_MARKER = re.compile(
    r"^\[(?P<at>[^\]]+)\] AI26 Laskin analysis (?P<kind>start|end)\b"
)


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def parse_time(value: Any) -> datetime | None:
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(float(value), tz=timezone.utc)
    text = str(value).strip()
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def iso(value: datetime | None) -> str | None:
    return value.astimezone(timezone.utc).isoformat() if value else None


def age_hours(value: datetime | None, now: datetime) -> float | None:
    if value is None:
        return None
    return max(0.0, (now - value).total_seconds() / 3600.0)


def git(path: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(path), *args],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
    )


def is_schema_affecting(path: str) -> bool:
    if path.startswith(SCHEMA_AFFECTING_PREFIXES):
        return True
    if not path.startswith("src/laclaugpt_data_collection/"):
        return False
    return any(hint in Path(path).name.lower() for hint in SCHEMA_FILENAME_HINTS)


def checkout_problem(path: Path) -> str | None:
    """Return a fixed checkout reason code, or None when acceptable."""
    try:
        root = git(path, "rev-parse", "--show-toplevel")
        if root.returncode or Path(root.stdout.strip()).resolve() != path.resolve():
            return "checkout_unavailable"
        branch = git(path, "symbolic-ref", "--quiet", "--short", "HEAD")
        if branch.returncode or branch.stdout.strip() != "main":
            return "not_main"
        upstream = git(path, "rev-parse", "--verify", "refs/remotes/origin/main")
        if upstream.returncode:
            return "origin_main_unavailable"
        ancestor = git(
            path, "merge-base", "--is-ancestor", "HEAD", "refs/remotes/origin/main"
        )
        if ancestor.returncode:
            return "not_ancestor_of_origin_main"
        dirty = git(path, "status", "--porcelain", "--untracked-files=no")
        if dirty.returncode or dirty.stdout.strip():
            return "dirty_or_unverified"
        # Behind is allowed for non-schema changes, but schema drift is fatal on
        # the next scheduled tick. Catch it before the stage spends a tick failing.
        behind = git(path, "rev-list", "--count", "HEAD..refs/remotes/origin/main")
        if behind.returncode:
            return "checkout_comparison_unavailable"
        if int(behind.stdout.strip() or "0") > 0:
            changed = git(path, "diff", "--name-only", "HEAD..refs/remotes/origin/main")
            if changed.returncode:
                return "checkout_diff_unavailable"
            if any(is_schema_affecting(name) for name in changed.stdout.splitlines()):
                return "schema_drift"
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return "checkout_unavailable"
    return None


def collection_status(
    health_path: Path, now: datetime, max_age_hours: float
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "stage": "collection",
        "reasons": [],
        "last_success": None,
        "age_hours": None,
    }
    if not health_path.is_file():
        result["reasons"].append("collection_health_unavailable")
        return result
    try:
        health = json.loads(health_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        result["reasons"].append("collection_health_unreadable")
        return result
    last_success = parse_time(health.get("last_success_at"))
    age = age_hours(last_success, now)
    result["last_success"] = iso(last_success)
    result["age_hours"] = round(age, 2) if age is not None else None
    if health.get("alert") is True:
        failures = health.get("consecutive_failures")
        result["reasons"].append(
            f"collection_alert_failures_{failures}"
            if isinstance(failures, int)
            else "collection_alert"
        )
    if last_success is None:
        result["reasons"].append("collection_success_unknown")
    elif age is not None and age > max_age_hours:
        result["reasons"].append(f"collection_stale_{age:.1f}h")
    return result


def read_tail(path: Path, max_bytes: int = 2_000_000) -> str:
    with path.open("rb") as handle:
        handle.seek(0, os.SEEK_END)
        size = handle.tell()
        handle.seek(max(0, size - max_bytes), os.SEEK_SET)
        raw = handle.read()
    return raw.decode("utf-8", errors="replace")


def analysis_status(
    log_path: Path, now: datetime, max_age_hours: float
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "stage": "analysis",
        "reasons": [],
        "last_end": None,
        "age_hours": None,
    }
    if not log_path.is_file():
        result["reasons"].append("analysis_log_unavailable")
        return result
    try:
        text = read_tail(log_path)
    except OSError:
        result["reasons"].append("analysis_log_unreadable")
        return result
    starts: list[datetime] = []
    ends: list[datetime] = []
    for line in text.splitlines():
        match = ANALYSIS_MARKER.match(line)
        if not match:
            continue
        at = parse_time(match.group("at"))
        if at is not None:
            (starts if match.group("kind") == "start" else ends).append(at)
    last_start = max(starts) if starts else None
    last_end = max(ends) if ends else None
    age = age_hours(last_end, now)
    result["last_end"] = iso(last_end)
    result["age_hours"] = round(age, 2) if age is not None else None
    if last_end is None:
        result["reasons"].append("analysis_no_completed_cycle")
    elif age is not None and age > max_age_hours:
        result["reasons"].append(f"analysis_stale_{age:.1f}h")
    if last_start is not None and (last_end is None or last_start > last_end):
        run_age = age_hours(last_start, now)
        if run_age is not None and run_age > max_age_hours:
            result["reasons"].append(f"analysis_cycle_stalled_{run_age:.1f}h")
    return result


def write_state(path: Path | None, state: dict[str, Any]) -> None:
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2, sort_keys=True)
            handle.write("\n")
        os.chmod(tmp_name, 0o600)
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


def read_state(path: Path | None) -> dict[str, Any]:
    if path is None or not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def send_hermes(hermes: Path, target: str, subject: str, body: str) -> tuple[bool, str]:
    try:
        completed = subprocess.run(
            [str(hermes), "send", "--to", target, "--subject", subject, "--file", "-"],
            input=body,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, type(exc).__name__
    if completed.returncode != 0:
        return False, (
            completed.stderr or completed.stdout or "hermes_send_failed"
        ).strip().splitlines()[-1][:200]
    return True, (completed.stdout or "sent").strip().splitlines()[-1][:200]


def message_for(result: dict[str, Any], recovered: bool = False) -> tuple[str, str]:
    collection = result["stages"]["collection"]
    analysis = result["stages"]["analysis"]
    reasons = result["reasons"]
    subject = "AI26 stage recovered" if recovered else "AI26 stage alert"
    lines = [
        "AI26 STAGE RECOVERED" if recovered else "AI26 STAGE ALERT",
        f"collection: {', '.join(collection['reasons']) or 'ok'}; last success {collection['last_success'] or 'unknown'}",
        f"analysis: {', '.join(analysis['reasons']) or 'ok'}; last end {analysis['last_end'] or 'unknown'}",
    ]
    if not recovered:
        lines.append("reasons: " + ", ".join(reasons))
        lines.append(
            "action: inspect the stage health/log; do not move a checkout while a stage is active."
        )
    return subject, "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collection", type=Path, required=True)
    parser.add_argument("--analysis", type=Path, required=True)
    parser.add_argument("--collection-health", type=Path, required=True)
    parser.add_argument("--analysis-log", type=Path, required=True)
    parser.add_argument("--collection-max-age-hours", type=float, default=3.0)
    parser.add_argument("--analysis-max-age-hours", type=float, default=4.5)
    parser.add_argument("--state", type=Path, default=None)
    parser.add_argument(
        "--notify-to", default=None, help="Hermes target, e.g. telegram:123"
    )
    parser.add_argument(
        "--hermes", type=Path, default=Path("/home/tomi/.local/bin/hermes")
    )
    parser.add_argument("--cooldown-hours", type=float, default=6.0)
    parser.add_argument("--now", default=None, help="ISO timestamp for tests")
    parser.add_argument(
        "--json", action="store_true", help="Emit JSON (always emitted on stdout)"
    )
    args = parser.parse_args(argv)

    now = parse_time(args.now) if args.now else utcnow()
    if now is None:
        print("invalid --now", file=sys.stderr)
        return 2

    collection = collection_status(
        args.collection_health, now, args.collection_max_age_hours
    )
    analysis = analysis_status(args.analysis_log, now, args.analysis_max_age_hours)
    checkout = {
        "collection": checkout_problem(args.collection),
        "analysis": checkout_problem(args.analysis),
    }
    reasons: list[str] = []
    for name in ("collection", "analysis"):
        if checkout[name]:
            reasons.append(f"{name}_{checkout[name]}")
        reasons.extend(
            f"{name}_{reason}" if not reason.startswith(f"{name}_") else reason
            for reason in (collection if name == "collection" else analysis)["reasons"]
        )
    result = {
        "status": "alert" if reasons else "ok",
        "checked_at": iso(now),
        "reasons": reasons,
        "checkout": checkout,
        "stages": {"collection": collection, "analysis": analysis},
    }

    state = read_state(args.state)
    previous_status = state.get("status")
    previously_alerting = previous_status == "alert"
    notification: dict[str, Any] = {"attempted": False, "sent": False}
    if args.notify_to and reasons:
        key = "|".join(reasons)
        last_key = state.get("last_notified_key")
        last_at = parse_time(state.get("last_notified_at"))
        due = (
            key != last_key
            or last_at is None
            or (now - last_at) > timedelta(hours=args.cooldown_hours)
        )
        if due:
            subject, body = message_for(result)
            sent, detail = send_hermes(args.hermes, args.notify_to, subject, body)
            notification = {"attempted": True, "sent": sent, "detail": detail}
            if sent:
                state["last_notified_key"] = key
                state["last_notified_at"] = iso(now)
    elif args.notify_to and not reasons and previously_alerting:
        subject, body = message_for(result, recovered=True)
        sent, detail = send_hermes(args.hermes, args.notify_to, subject, body)
        notification = {
            "attempted": True,
            "sent": sent,
            "recovered": sent,
            "detail": detail,
        }
        if sent:
            state["last_notified_key"] = "recovered"
            state["last_notified_at"] = iso(now)

    result["notification"] = notification
    state.update(
        {
            "status": result["status"],
            "reasons": reasons,
            "checked_at": result["checked_at"],
            "stages": result["stages"],
        }
    )
    write_state(args.state, state)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if reasons else 0


if __name__ == "__main__":
    raise SystemExit(main())
