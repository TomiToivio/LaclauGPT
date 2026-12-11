# AI26 checkout alarm (#152)

Independent, read-only first increment for the repeated production branch incident. Existing stage guards remain authoritative. No automatic checkout, fetch, reset, deployment or stage invocation.

On an authorized host, from a reviewed pinned copy of this script, run with the two actual production checkout paths:

```sh
python3 scripts/ai26_checkout_watchdog.py --collection "$COLLECTION_CHECKOUT" --analysis "$ANALYSIS_CHECKOUT"
```

Healthy: no output, exit 0. Unhealthy: stage and reason only, exit 1. Checks exact checkout root, main branch, local origin/main ref, ancestry and tracked working-tree changes. Behind main is accepted (existing runtime guard still determines compatibility); detached pin is intentionally flagged by this main-only watchdog. It does not fetch or certify freshness of origin/main, process health or successful analysis.

Schedule independently of stage cron (e.g. every 15 minutes). Configure private operator MAILTO and working cron mail delivery; stdout must not be redirected into a log. Alternatively configure an existing private monitoring service to alert on nonzero exit. Confirm receipt with an isolated synthetic bad checkout, then confirm normal silence. Repeated failures deliberately notify each tick until repaired; configure deduplication in the monitoring service if needed. No recipient is assumed or embedded.

Production owner must separately restrict agents' write access to the production checkout and Git metadata, isolate development clones, schedule locked maintenance, and verify denial of agent writes. Do not chmod/chown active deployments without owner approval. Root can bypass permission separation. Actual stage-health heartbeat and stale-success alerting remain pending integration with existing stage health files; this increment detects branch incidents independently even if the stage never runs. Keep #152 open until delivery, checkout isolation and live health verified.

For the freshness/schema-drift companion that reads the collection health file and analysis log, see [`AI26_STAGE_WATCHDOG.md`](AI26_STAGE_WATCHDOG.md).