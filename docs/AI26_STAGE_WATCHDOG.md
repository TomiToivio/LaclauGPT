# AI26 stage watchdog (#152)

Independent, read-only watchdog for the two AI26 production stages on Laskin. It complements the stage guards, which remain authoritative and fail closed.

`scripts/ai26_stage_watchdog.py` checks:

- collection and analysis are on `main`, clean, and not ahead/diverged;
- a collection checkout that is behind `origin/main` is accepted for non-schema changes, but `schema_drift` is reported immediately because the next runtime check will fail closed;
- the collection health file exists, is readable, has no active alert, and has a recent `last_success_at`;
- the analysis log exists and contains a recent completed cycle; a still-running cycle is allowed up to `--analysis-max-age-hours` (default 4.5 h, above the observed 110-minute healthy maximum).

The collection default is `--collection-max-age-hours 3.0`. A collection stage is hourly and should usually finish in under a minute; the larger analysis allowance prevents a healthy long cycle from being reported as stale.

It emits fixed reason codes and never prints checkout paths or log contents. Exit 0 is healthy; exit 1 is unhealthy. It does not fetch, checkout, reset, deploy, invoke a stage or write canonical data.

## Operator delivery

The script can send through an existing Hermes target:

```sh
python3 scripts/ai26_stage_watchdog.py \
  --collection "$COLLECTION_CHECKOUT" \
  --analysis "$ANALYSIS_CHECKOUT" \
  --collection-health "$COLLECTION_HEALTH" \
  --analysis-log "$ANALYSIS_LOG" \
  --state "$WATCHDOG_STATE" \
  --notify-to "telegram:<operator-chat-id>"
```

Notifications are deduplicated by reason set and repeated at most once per `--cooldown-hours` (default 6 h). A recovery notice is sent once after an alert clears. State is written atomically with mode 600 and contains reason codes and timestamps only.

## Laskin cron shape

Run independently of the stage cron, e.g. every 15 minutes:

```cron
*/15 * * * * /usr/bin/python3 /home/tomi/.local/bin/ai26_stage_watchdog.py \
  --collection /mnt/workspace/LaclauGPT-Data-Collection \
  --analysis /mnt/workspace/LaclauGPT-Data-Analysis \
  --collection-health /mnt/workspace/LaclauGPT-Data-Collection/data/status/ai26-laskin-collect.health.json \
  --analysis-log /mnt/workspace/LaclauGPT-Private/runtime/ai26/analysis/ai26-laskin-analysis.log \
  --state /mnt/workspace/LaclauGPT-Data-Collection/data/status/ai26-stage-watchdog.state.json \
  --notify-to "telegram:<operator-chat-id>" \
  >> /mnt/workspace/LaclauGPT-Data-Collection/data/logs/ai26-stage-watchdog.log 2>&1
```

The recipient is configured in the cron line, not committed. Do not redirect stdout into the stage log: separate files keep the alarm visible. Keep the Hermes delivery target private. A failed delivery is reported in the watchdog JSON and leaves the process exit non-zero; cron output remains the fallback.

## Verification required

Run the self-test directly; it is kept under `scripts/` because the meta-repository has no root `tests/` directory by contract:

```sh
python -m pytest -q scripts/ai26_stage_watchdog_test.py
```

- Healthy case: no notification, exit 0, state `ok`.
- Wrong branch: `not_main` and exit 1.
- Behind with a schema-affecting path: `schema_drift` and exit 1, before the stage burns a tick.
- Missing/stale collection health: `collection_health_unavailable` / `collection_stale_*h`.
- Missing/stale analysis log: `analysis_log_unavailable` / `analysis_stale_*h`.
- Real notification receipt through the configured private channel.
- Confirmation that an agent session cannot write the production checkout is still a host-owner decision. The watchdog detects the incident; it does not prevent it.

This increment does not close #152 by itself. It closes the alarm gap for freshness and schema drift, but production checkout isolation and the deploy-vs-pinned-release decision remain operator decisions.
