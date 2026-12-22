# Optional Stage 3 — the Discursive-Material Knot as a NoöPunk strategy game (#409)

**Status:** optional, experimental Stage 3 companion — synthetic data only; not part of the
default pipeline. The game and its simulation engine live in
[NoöPunk #1358](https://github.com/TomiToivio/NooPunk/issues/1358) (`src/social_sim/knot_game.py`);
this repository owns only the **Stage 3 mapping** and the **reproducibility example** below.
Nothing here changes Stage 1 (multimodal social semiotics) or Stage 2 (Laclau–Mouffe discourse
theory).

## The game in one paragraph

*Who owns the night shift?* — Helsinki, 2045. A blackout is coming. The player is the Grid
Workers' Cooperative; two rival AI labs, the cooperative and a neighbourhood mesh network all
demand "safe AI". Over six turns the player makes one **public move** (links a demand to the
meaning of "safe AI": `jobs`, `neighbourhood_power`, `lab_oversight`) and one **infrastructure
move** (`bargain_substation`, `reroute_compute`, `deal_with_lab`). An automated dispatcher sheds
residential load to protect a hospital; alliances form and split; a city vote ends the run.
Every actor, resource and event is synthetic. The rules are our experimental interpretation of
the theory, not a claim about any real city, lab or election.

## Research question

> When does a coalition that wins the meaning of "safe AI" also gain control of the
> infrastructure needed to enact it? Under what conditions does control of the grid reshape the
> coalition instead?

## The mapping: theoretical lens → rule → what the event log records

| Theoretical lens | Rule in the game (`rules_version: knot-game-v1`) | What the event log records |
|---|---|---|
| **Laclau** · articulation, equivalence, antagonism | `articulation.link_demand` links a demand to "safe AI"; joining and walk-out events (`coalition.join`, `coalition.walkout`); `coalition.blackout_test` | `demand`, `actor`, coalition membership before/after (`before.allies` → `after.allies`), exclusions |
| **DeLanda** · assemblages and capacities | `reroute_compute` fires only with **access** (the east substation) **and** an ally; a move without them is **blocked** (`capacity.requires_access`, `capacity.requires_ally`) | `resource`, `before`/`after`, the rule that fired; which dependency enabled or blocked the transfer |
| **Deleuze & Guattari** · deterritorialisation / reterritorialisation | `deterritorialisation.reroute` moves `cluster_control` from `lab_north` to `coop`; `deal.cut_with_lab` stabilises another dependency instead | `resource: cluster`, before/after `cluster_control`, turn |
| **Carpentier** · the discursive-material knot | the same `safety_chain` is tested against the material grid every turn (blackout test, substation state) | the turn where meaning and material state changed each other (`turn`, `before`/`after`) |

## The shared event format (agreed with NoöPunk #1348 / #1358)

One JSON object per event; the fields are the ones this issue asks for (seed, rules version,
turn, actor, action, demand, affected resource, before/after state, the rule that fired):

```json
{
  "seq": 3,
  "event_id": "knot-6f0c…",
  "seed": 7,
  "rules_version": "knot-game-v1",
  "turn": 1,
  "actor": "coop",
  "action": "reroute_compute",
  "demand": "",
  "resource": "cluster",
  "before": {"cluster_control": "lab_north"},
  "after": {"cluster_control": "lab_north"},
  "rule": "capacity.requires_access",
  "detail": "blocked: the cooperative has no access right to the east feeder"
}
```

`event_id` hashes the event's own content; `event_digest` hashes the whole stream. A run
record holds `seed`, `rules_version`, `script`, `coop_veto`, `events`, `final_state`, `report`,
`recap`, `event_digest`.

## The reproducible experiment

**Same seed (7), same scripted choices, one changed rule: `coop_veto`.**

Script (six turns, `demand+infra`):

```
lab_oversight+reroute_compute,
jobs+bargain_substation,
neighbourhood_power+reroute_compute,
neighbourhood_power+reroute_compute,
neighbourhood_power+reroute_compute,
neighbourhood_power+reroute_compute
```

The script leaves the east feeder locked on turn 1 (it tries `reroute_compute` before access).
At the end of turn 1 the incumbent lab asks for the locked east feeder: with `coop_veto=True`
the cooperative's operator **vetoes** the transfer (`veto.operator`, blocked); with
`coop_veto=False` the transfer **executes** (`transfer.executes`: east → `lab_north`).

**How blocked actions resolve.** A blocked action is not silently skipped: it emits an event
with `before == after`, the rule name (`capacity.requires_access`, `capacity.requires_ally`,
`capacity.already_owned`, `veto.operator`) and a `detail` sentence. The state is unchanged.

**Comparison** (fixture: `fixtures/stage3_knot/knot_veto_experiment_v1.json`):

| outcome | with veto | without veto |
|---|---|---|
| coalition membership | `coop, mesh, city` | `coop, mesh, city` |
| vote | coop 85–15 | coop 85–15 |
| vote winner | `coop` | `coop` |
| effective cluster control | **`coop`** | **`lab_north`** |
| neighbourhood outages | turns 3 and 5 (residential –30 each) | turns 3 and 5 (residential –30 each) |
| `mandate_without_machines` | false | **true** |

**Where the runs diverge.** Turn 1: `veto.operator` (blocked) vs `transfer.executes` (east →
`lab_north`). From then on the runs differ silently in the state: with the east feeder gone,
every later `bargain_substation`/`reroute_compute` is blocked; with the veto the cooperative
bargains on turn 2 and reroutes on turn 3. So: **same mandate, different machinery** — the
coalition wins "safe AI" either way, but only the veto rule lets it enact the meaning.

## Example log and replay check

* Fixture: `fixtures/stage3_knot/knot_veto_experiment_v1.json` (two runs + comparison).
* Replay check: `python3 scripts/verify_stage3_knot_409.py` — checks the event format, the
  digest, that blocked actions leave state unchanged, the divergence turn and the report
  numbers without re-implementing the engine.
* To produce the log from scratch (NoöPunk checkout):

  ```bash
  PYTHONPATH=src python -m social_sim.knot_game --seed 7 --script "<the script above>" --json with_veto.json
  PYTHONPATH=src python -m social_sim.knot_game --seed 7 --script "<the script above>" --no-veto --json without_veto.json
  ```

## Teaching exercise (challenge one modelling assumption)

1. Read the two reports. The only rule that differs is `coop_veto`. Find the first turn where
   the event streams diverge and say which state change carries the difference to the vote.
2. Pick **one** modelling assumption and write what you think should replace it — for example:
   - the dispatcher always sheds residential load before the hospital (rule
     `dispatcher.protect_hospital`);
   - an ally's vote weight is fixed (coop 30, mesh 25, city 30);
   - a blackout punishes only an ally whose signature demand is missing from the chain.
3. State what outcome you predict under your rule change, and what result would make you
   abandon your prediction.

**Recorded events vs theoretical interpretation.** `before`/`after`, `rule` and `resource` are
the recorded mechanism (what the rules did). The lens column — articulation, assemblage
capacity, deterritorialisation, the knot — is an **interpretation** placed on those records.
The runs illustrate consequences of the stated assumptions; they cannot establish real-world
causality.

## Limits and scope

* Synthetic actors, resources and one scenario; one experimental rule set (`knot-game-v1`).
* The `dispatcher` and `coop_veto` rules are stated assumptions, not models of real grid
  operations or of any legal veto.
* The theory mapping is heuristic: Laclau, DeLanda, Deleuze & Guattari and Carpentier are not
  validated causal mechanisms in this example.
* No LLM, network call, real dataset or research record is read; no change to the default
  Collection → Analysis → Visualization pipeline, its review requirements or Stage 1/2.
* Turning this into an analytical method would need the normal review path for new methods.

## Links

* Game, rules and shared event format: TomiToivio/NooPunk#1358 (companion #1348; wider
  integration #1355; the detective game #1350 stays first).
* Optional Stage 3 background: #190 and #373.

---

*Edited collaboratively by the human–LLM–language–internet assemblage:
Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.*
AI (愛) - Don't Collapse The Wave Function! (ΨΦ愛)
