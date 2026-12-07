"""Tests for the independent AI26 stage watchdog (#152)."""

from __future__ import annotations

import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "ai26_stage_watchdog.py"
spec = importlib.util.spec_from_file_location("ai26_stage_watchdog", MODULE_PATH)
watchdog = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(watchdog)

NOW = datetime(2026, 12, 7, 21, 0, tzinfo=timezone.utc)


def write_health(path: Path, **overrides):
    data = {
        "alert": False,
        "consecutive_failures": 0,
        "last_finished_at": "2026-12-07T20:30:00+00:00",
        "last_status": 0,
        "last_success_at": "2026-12-07T20:30:00+00:00",
    }
    data.update(overrides)
    path.write_text(json.dumps(data), encoding="utf-8")


def write_log(path: Path, *lines: str):
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_collection_healthy(tmp_path: Path):
    health = tmp_path / "health.json"
    write_health(health)
    result = watchdog.collection_status(health, NOW, 3.0)
    assert result["reasons"] == []
    assert result["age_hours"] == 0.5


def test_collection_alert(tmp_path: Path):
    health = tmp_path / "health.json"
    write_health(health, alert=True, consecutive_failures=13)
    result = watchdog.collection_status(health, NOW, 3.0)
    assert "collection_alert_failures_13" in result["reasons"]


def test_collection_stale(tmp_path: Path):
    health = tmp_path / "health.json"
    write_health(health, last_success_at="2026-12-07T06:00:00+00:00")
    result = watchdog.collection_status(health, NOW, 3.0)
    assert "collection_stale_15.0h" in result["reasons"]


def test_collection_missing(tmp_path: Path):
    result = watchdog.collection_status(tmp_path / "absent.json", NOW, 3.0)
    assert result["reasons"] == ["collection_health_unavailable"]


def test_analysis_healthy(tmp_path: Path):
    log = tmp_path / "analysis.log"
    write_log(
        log,
        "[2026-12-07T20:00:00+00:00] AI26 Laskin analysis start run=x",
        "[2026-12-07T20:30:00+00:00] AI26 Laskin analysis end worker_status=0",
    )
    result = watchdog.analysis_status(log, NOW, 3.0)
    assert result["reasons"] == []
    assert result["age_hours"] == 0.5


def test_analysis_stale(tmp_path: Path):
    log = tmp_path / "analysis.log"
    write_log(
        log,
        "[2026-12-07T06:00:00+00:00] AI26 Laskin analysis start run=x",
        "[2026-12-07T06:30:00+00:00] AI26 Laskin analysis end worker_status=0",
    )
    result = watchdog.analysis_status(log, NOW, 3.0)
    assert "analysis_stale_14.5h" in result["reasons"]


def test_analysis_long_cycle_is_not_stale(tmp_path: Path):
    log = tmp_path / "analysis.log"
    write_log(
        log,
        "[2026-12-07T16:00:00+00:00] AI26 Laskin analysis start run=x",
        "[2026-12-07T16:30:00+00:00] AI26 Laskin analysis end worker_status=0",
    )
    result = watchdog.analysis_status(log, NOW, 4.5)
    assert result["reasons"] == []


def test_analysis_stalled_running_cycle(tmp_path: Path):
    log = tmp_path / "analysis.log"
    write_log(
        log,
        "[2026-12-07T14:00:00+00:00] AI26 Laskin analysis end worker_status=0",
        "[2026-12-07T15:00:00+00:00] AI26 Laskin analysis start run=x",
    )
    result = watchdog.analysis_status(log, NOW, 3.0)
    assert "analysis_stale_7.0h" in result["reasons"]
    assert "analysis_cycle_stalled_6.0h" in result["reasons"]


def test_analysis_missing(tmp_path: Path):
    result = watchdog.analysis_status(tmp_path / "absent.log", NOW, 3.0)
    assert result["reasons"] == ["analysis_log_unavailable"]


def test_schema_paths():
    assert watchdog.is_schema_affecting("schemas/field-report-v1.schema.json")
    assert watchdog.is_schema_affecting("src/laclaugpt_data_collection/models.py")
    assert not watchdog.is_schema_affecting("README.md")


def test_checkout_schema_drift(tmp_path: Path):
    import subprocess

    repo = tmp_path / "checkout"
    repo.mkdir()

    def run(*args):
        subprocess.run(
            ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
        )

    run("init", "-q", "-b", "main")
    run("config", "user.email", "test@example.invalid")
    run("config", "user.name", "Test")
    (repo / "README.md").write_text("base\n", encoding="utf-8")
    run("add", "README.md")
    run("commit", "-q", "-m", "base")
    run("update-ref", "refs/remotes/origin/main", "HEAD")
    (repo / "schemas").mkdir()
    (repo / "schemas" / "new.schema.json").write_text("{}\n", encoding="utf-8")
    run("add", "schemas/new.schema.json")
    run("commit", "-q", "-m", "schema")
    run("update-ref", "refs/remotes/origin/main", "HEAD")
    run("reset", "-q", "--hard", "HEAD~1")
    assert watchdog.checkout_problem(repo) == "schema_drift"


def test_main_healthy_without_notification(tmp_path: Path, monkeypatch, capsys):
    health = tmp_path / "health.json"
    log = tmp_path / "analysis.log"
    state = tmp_path / "state.json"
    write_health(health)
    write_log(
        log, "[2026-12-07T20:30:00+00:00] AI26 Laskin analysis end worker_status=0"
    )
    monkeypatch.setattr(watchdog, "checkout_problem", lambda path: None)
    rc = watchdog.main(
        [
            "--collection",
            str(tmp_path),
            "--analysis",
            str(tmp_path),
            "--collection-health",
            str(health),
            "--analysis-log",
            str(log),
            "--state",
            str(state),
            "--now",
            NOW.isoformat(),
        ]
    )
    assert rc == 0
    result = json.loads(capsys.readouterr().out)
    assert result["status"] == "ok"
    assert result["notification"]["attempted"] is False
    assert json.loads(state.read_text())["status"] == "ok"


def test_main_alert_writes_state(tmp_path: Path, monkeypatch, capsys):
    health = tmp_path / "health.json"
    log = tmp_path / "analysis.log"
    state = tmp_path / "state.json"
    write_health(health, alert=True, consecutive_failures=2)
    write_log(
        log, "[2026-12-07T20:30:00+00:00] AI26 Laskin analysis end worker_status=0"
    )
    monkeypatch.setattr(watchdog, "checkout_problem", lambda path: None)
    rc = watchdog.main(
        [
            "--collection",
            str(tmp_path),
            "--analysis",
            str(tmp_path),
            "--collection-health",
            str(health),
            "--analysis-log",
            str(log),
            "--state",
            str(state),
            "--now",
            NOW.isoformat(),
        ]
    )
    assert rc == 1
    result = json.loads(capsys.readouterr().out)
    assert result["status"] == "alert"
    assert "collection_alert_failures_2" in result["reasons"]
    stored = json.loads(state.read_text())
    assert stored["status"] == "alert"
    assert "last_notified_key" not in stored


def test_send_dedup_and_recovery(tmp_path: Path, monkeypatch, capsys):
    health = tmp_path / "health.json"
    log = tmp_path / "analysis.log"
    state = tmp_path / "state.json"
    write_health(health, alert=True, consecutive_failures=2)
    write_log(
        log, "[2026-12-07T20:30:00+00:00] AI26 Laskin analysis end worker_status=0"
    )
    monkeypatch.setattr(watchdog, "checkout_problem", lambda path: None)
    sent: list[tuple[str, str, str]] = []

    def fake_send(hermes, target, subject, body):
        sent.append((str(hermes), subject, body))
        return True, "ok"

    monkeypatch.setattr(watchdog, "send_hermes", fake_send)
    args = [
        "--collection",
        str(tmp_path),
        "--analysis",
        str(tmp_path),
        "--collection-health",
        str(health),
        "--analysis-log",
        str(log),
        "--state",
        str(state),
        "--notify-to",
        "telegram:test",
        "--now",
        NOW.isoformat(),
    ]
    assert watchdog.main(args) == 1
    assert len(sent) == 1
    capsys.readouterr()
    assert watchdog.main(args) == 1
    assert len(sent) == 1
    write_health(health)
    assert watchdog.main(args) == 0
    assert len(sent) == 2
    assert sent[-1][1] == "AI26 stage recovered"
