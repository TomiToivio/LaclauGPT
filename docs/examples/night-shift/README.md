# Night Shift | Can the winner take control?

Optional Stage 3 teaching example for #409. All actors and events are invented. The game lives in [NoöPunk #1358](https://github.com/TomiToivio/NooPunk/issues/1358). No core pipeline changes, empirical claims or dependencies.

## Try it

Open the downloaded NoöPunk experiments/night-shift/index.html in a modern browser. Choose seed 24 and turn off Grid veto, then press New shift. Choose Jobs and Reroute once, then Homes and Reroute five times. Repeat with the veto enabled. The locked substation consumes the first two attempts. The hospital stays lit and each district loses one hour. On turn 3 Mesh reaches two trust, opens the substation and displaces Sisu. The seed sets the load schedule. It does not sample a population.

With Node 18+ and both reviewed checkouts side by side, run from their parent directory.

~~~sh
node NooPunk/experiments/night-shift/check.cjs
node NooPunk/experiments/night-shift/check.cjs --pair > pair.json
node LaclauGPT/docs/examples/night-shift/compare.cjs pair.json
~~~

For an exported game, pass its JSON filename to check.cjs instead of --pair. It recomputes every state and compares the entire log. The comparator accepts the fixed pair in off/on order and checks continuity and expected results. A single run cannot establish a general effect.

| Grid veto | Grid allies | Vote | Operator | Kallio cuts | Pasila cuts |
|---|---|---|---|---:|---:|
| Off | Mesh | Sisu | Sisu | 1 | 1 |
| On | Mesh | Sisu | Grid | 1 | 1 |

The first 19 events match. At turn 6, event 20, Sisu has the mandate and the substation is open. Only the veto blocks the transfer. The rule acts after dispatch, so it cannot change earlier outages.

## Reading the record

The envelope contains version, seed, veto, choices, events and final. Each choice is a pair of zero-based indexes into [Homes, Jobs, Oversight] and [Reroute, Sisu deal, Iris deal]. Trust uses Mesh, Sisu, Iris order. Outages use Kallio, Pasila order. Each event records turn, actor, action, demand (the public frame that hour), resource, rule, before and after. The last two include allies, trust, substation access, outages, current dark district, mandate and operator.

Example event excerpt from the veto run, with unchanged fields omitted.

~~~json
{"turn":6,"actor":"Operator","action":"Transfer","demand":"Homes",
 "resource":"Cluster","rule":"Grid veto blocks handover to Sisu",
 "before":{"mandate":"Sisu","operator":"Grid","open":true},
 "after":{"mandate":"Sisu","operator":"Grid","open":true}}
~~~

## Interpretive exercise

Use Carpentier’s discursive-material knot to read the loop in both directions. Promises can unlock equipment. Cuts can erode support. Keep the following readings separate from logged facts.

| Lens | Observable trace | Question for discussion |
|---|---|---|
| Laclau | Grid links safety to jobs and later homes. Lab demands penalize the rival. | Is a shared demand enough to infer equivalence? Which exclusions follow from the rules alone? |
| DeLanda | Mandate, access, operator and veto jointly condition a transfer. | Which relation gives the winner the capacity to act? |
| Deleuze and Guattari | Rerouting displaces Sisu on turn 3. The final transfer can restore it. | When does loosening a dependency lead to another stable arrangement? |

Replay turn 6 with Jobs and Reroute. Explain why the two-trust threshold now matters. Propose a different threshold or voting rule and predict which result would change. Trust, tie-breaking and the automatic veto are modelling assumptions. Review any proposed analytical use separately under #190 and #373.

Edited collaboratively by Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.

AI (愛) - Don't Collapse The Wave Function!
