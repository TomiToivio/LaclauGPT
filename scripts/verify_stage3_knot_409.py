#!/usr/bin/env python3
"""Verify the optional Stage 3 Knot-game reproducibility example (#409).

The game engine lives in NoöPunk (`TomiToivio/NooPunk`, `src/social_sim/knot_game.py`,
issue #1358). LaclauGPT owns only this reproducibility example: the mapping document
`docs/proposals/STAGE3_KNOT_GAME_409.md` and the synthetic fixture
`fixtures/stage3_knot/knot_veto_experiment_v1.json` (two runs of the same seed and scripted
choices that differ only in `coop_veto`).

This script checks the recorded log without re-implementing the engine:

* every event carries the shared event format fields;
* the recorded `event_digest` matches the event stream;
* a blocked action never changes state (`before == after`);
* the two runs differ in exactly the changed variable and diverge on the documented turn;
* the report numbers (coalition, vote, cluster control, outages) agree with the events.

Exit codes: 0 pass, 1 a check failed.

Usage: python scripts/verify_stage3_knot_409.py [--fixture PATH]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures" / "stage3_knot" / "knot_veto_experiment_v1.json"
DOC = ROOT / "docs" / "proposals" / "STAGE3_KNOT_GAME_409.md"

EVENT_FIELDS = (
    "seq",
    "event_id",
    "seed",
    "rules_version",
    "turn",
    "actor",
    "action",
    "demand",
    "resource",
    "before",
    "after",
    "rule",
)

VOTE_WEIGHTS = {"coop": 30, "mesh": 25, "city": 30}


def event_digest(events: list[dict]) -> str:
    blob = json.dumps(events, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def check_run(name: str, run: dict, failures: list[str]) -> None:
    events = run.get("events") or []
    if not events:
        failures.append(f"{name}: no events recorded")
        return
    for i, e in enumerate(events):
        missing = [f for f in EVENT_FIELDS if f not in e]
        if missing:
            failures.append(f"{name}: event {i} misses fields {missing}")
            break
        if e["seq"] != i:
            failures.append(f"{name}: event {i} seq={e['seq']}")
        if not (1 <= e["turn"] <= 6):
            failures.append(f"{name}: event {i} turn out of range: {e['turn']}")
        if not e["rule"]:
            failures.append(f"{name}: event {i} names no rule")
        if not str(e["event_id"]).startswith("knot-"):
            failures.append(f"{name}: event {i} event_id is not a knot id")
        if "blocked" in str(e.get("detail", "")) and e["before"] != e["after"]:
            failures.append(f"{name}: blocked event {i} changed state")

    if run.get("event_digest") != event_digest(events):
        failures.append(f"{name}: event_digest does not match the event stream")

    report = run.get("report") or {}
    shed = [e for e in events if e["action"] == "shed_load"]
    if len(shed) != len(report.get("outages", [])):
        failures.append(f"{name}: shed_load events != report outages")
    if report.get("hospital_power") != 100:
        failures.append(f"{name}: hospital power is not protected")
    if sum(o.get("units", 0) for o in report.get("outages", [])) != 100 - report.get(
        "residential_power", 100
    ):
        failures.append(f"{name}: residential power does not match the shed units")
    coalition = sum(VOTE_WEIGHTS.get(f, 0) for f in report.get("allies", []))
    if report.get("vote", {}).get("coalition_votes") != coalition:
        failures.append(f"{name}: vote coalition_votes != sum of ally weights")


def _check_fixture_header(fixture: dict) -> list[str]:
    failures: list[str] = []
    if fixture.get("schema_version") != "stage3-knot-experiment/1.0":
        failures.append("schema_version is not stage3-knot-experiment/1.0")
    if fixture.get("seed") != 7:
        failures.append("seed is not the documented 7")
    if fixture.get("changed_variable") != "coop_veto":
        failures.append("changed_variable is not coop_veto")
    script = fixture.get("script") or []
    if len(script) != 6:
        failures.append(f"script does not have six turns: {len(script)}")
    return failures


def _check_fixture_runs(fixture: dict) -> list[str]:
    failures: list[str] = []
    script = fixture.get("script") or []
    runs = fixture.get("runs") or {}
    for name in ("with_veto", "without_veto"):
        if name not in runs:
            failures.append(f"missing run {name}")
            continue
        if runs[name].get("script") != script:
            failures.append(f"{name}: script differs from the shared script")
        if runs[name].get("seed") != fixture.get("seed"):
            failures.append(f"{name}: seed differs")
        check_run(name, runs[name], failures)
    return failures


def _check_veto_pair(fixture: dict, runs: dict) -> list[str]:
    failures: list[str] = []
    a, b = runs["with_veto"], runs["without_veto"]
    if a.get("coop_veto") is not True or b.get("coop_veto") is not False:
        failures.append("the runs do not differ exactly in coop_veto")
    if a["event_digest"] == b["event_digest"]:
        failures.append("the two runs have identical digests")

    # the runs diverge on the documented turn and in the recorded way
    first = None
    for x, y in zip(a["events"], b["events"]):
        if x != y:
            first = x["turn"]
            break
    comp = fixture.get("comparison") or {}
    if first is None or first != comp.get("first_divergent_turn"):
        failures.append(
            f"first divergent turn {first} != comparison {comp.get('first_divergent_turn')}"
        )
    if first != 1:
        failures.append("the documented divergence is on turn 1")
    if not any(e["rule"] == "veto.operator" for e in a["events"] if e["turn"] == 1):
        failures.append("with_veto: no veto.operator event on turn 1")
    if not any(e["rule"] == "transfer.executes" for e in b["events"] if e["turn"] == 1):
        failures.append("without_veto: no transfer.executes event on turn 1")
    return failures


def _check_reports(a: dict, b: dict, comp: dict) -> list[str]:
    failures: list[str] = []
    ra, rb = a["report"], b["report"]
    if (ra["mandate_winner"], rb["mandate_winner"]) != ("coop", "coop"):
        failures.append("both runs should have the coop winning the mandate")
    if (ra["cluster_control"], rb["cluster_control"]) != ("coop", "lab_north"):
        failures.append("cluster control comparison is not (coop, lab_north)")
    if ra["allies"] != rb["allies"]:
        failures.append("coalition membership differs between the runs")
    if len(ra["outages"]) != len(rb["outages"]):
        failures.append("outage counts differ between the runs")
    if (
        ra["mandate_without_machines"] is not False
        or rb["mandate_without_machines"] is not True
    ):
        failures.append("mandate_without_machines flags are not False/True")
    if comp.get("cluster_control") != ["coop", "lab_north"]:
        failures.append("comparison.cluster_control is not (coop, lab_north)")
    if comp.get("outages") != [len(ra["outages"]), len(rb["outages"])]:
        failures.append("comparison.outages does not match the reports")
    if comp.get("allies") != [ra["allies"], rb["allies"]]:
        failures.append("comparison.allies does not match the reports")
    return failures


def check_fixture(fixture: dict) -> list[str]:
    failures = _check_fixture_header(fixture)
    failures.extend(_check_fixture_runs(fixture))
    if failures:
        return failures

    runs = fixture["runs"]
    failures.extend(_check_veto_pair(fixture, runs))
    failures.extend(
        _check_reports(
            runs["with_veto"], runs["without_veto"], fixture.get("comparison") or {}
        )
    )
    if not DOC.exists():
        failures.append(f"missing mapping document {DOC.relative_to(ROOT)}")
    return failures


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fixture", type=Path, default=FIXTURE)
    args = ap.parse_args(argv)
    fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
    failures = check_fixture(fixture)
    if failures:
        print("STAGE3 KNOT EXAMPLE FAILURES:")
        for f in failures:
            print(" -", f)
        return 1
    print(
        "stage3 knot example: all checks hold "
        f"({len(fixture['runs']['with_veto']['events'])} events x 2 runs, "
        f"first divergence turn {fixture['comparison']['first_divergent_turn']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
