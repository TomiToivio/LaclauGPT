# Daily LaclauGPT report mode

Supporting reference for the daily project-wide job. The canonical skill
(`skills/laclaugpt/SKILL.md`) supplies the publication policy, manuscript
ownership and branch rules; this file supplies the report-specific method.

Use this skill for the user-approved daily public LaclauGPT research and development report. The report is written to `docs/reports/YYYY-MM-DD.md` in the main public repository.

## Umbrella standing assignment (#177)

This is the one umbrella daily job, at 18:00 Europe/Helsinki on NooPunk. On every run:

1. Read issue #177 (the standing assignment and acceptance checklist) and issue #149
   (the December deadline and release tracker). Calculate days remaining in
   Europe/Helsinki; do not invent a deadline.
2. Check #171 before changing any job or skill. One umbrella job, one report, no
   duplicate schedules. The three component daily jobs remain separate.
3. Write the public report to `docs/reports/YYYY-MM-DD.md` in `TomiToivio/LaclauGPT`.
   Preserve every module-written section already in that file; add or refresh one
   clearly labelled umbrella coordination section. Never overwrite a sibling's work.
4. Keep private diagnostics under the private root, not in the public report: access
   limits, host paths, retry details and sensitive operational evidence.
5. Deliver the public-safe summary to Tomi on Telegram and to
   `tomi.toivio@helsinki.fi`. A run with only one channel is incomplete; report a
   channel failure honestly and retry once without duplicating a successful send.
6. Verify the pushed report commit, the report content and both delivery outcomes
   before the final response. Leave the job and the live host as found.

The umbrella agent coordinates; it does not take over module implementations. Route
concrete fixes to the owning repository and check for an existing issue, branch or PR
first.

## Inputs to inspect each run

Review the current public state of:

1. `TomiToivio/LaclauGPT`
2. `TomiToivio/LaclauGPT-Data-Collection`
3. `TomiToivio/LaclauGPT-Data-Analysis`
4. `TomiToivio/LaclauGPT-Data-Visualization`

For all four, inspect relevant recent commits, open issues/PRs, CI/test status, unresolved review discussion and important documentation changes. Search before creating duplicate work.

Also read [`MANUSCRIPTS.md`](https://github.com/TomiToivio/LaclauGPT/blob/main/MANUSCRIPTS.md), the manuscript relevant to the day's scope (the AI26 project plan for AI26 work; the AC/DT drafts for theory/method; preliminary results only when evidence exists), `THEORY.md`, AI26 reference material, the previous daily report when available, and new entries in the private literature archive (`LaclauGPT-Private/literature/`).

## Research/news scan

Search current public sources for:

- important AI/AGI/LLM developments relevant to AI26;
- policy, labour, protest, civil-society, industry/lab and online-discourse developments that may affect AI26 signifiers/formations;
- new peer-reviewed papers and credible preprints relevant to AI26 theory, discourse analysis, Critical AI Studies, AI governance, accelerationism, x-risk/doomerism, labour, political economy and sociotechnical imaginaries;
- methodological developments relevant to LLM-assisted qualitative/discourse analysis, multimodal analysis, NLP/social data science and evidence-linked human-in-the-loop research.

Prefer primary scientific sources, official documents and high-quality journalism. Record publication/event dates. Distinguish source facts from interpretation. Do not predict electoral outcomes, endorse political actors, or turn external ideological labels into automatic classifications.

When a substantial new scientific source is genuinely relevant, write or update a note in the private repository under `LaclauGPT-Private/literature/`, following its README: citation, file hash, summary, relevance. Public repositories publish no literature summaries — do not add one here. Maintain the compact source index in `TomiToivio/LaclauGPT-Private` at `literature/archive/SOURCES.md`, which is where the public workspace landed (#153). Never recreate the index in a public repository. Notes must be concise, source-grounded, and copyright-safe.

## Paper review

Comment on meaningful changes, tensions, omissions or implications in the relevant manuscript(s), never in more than one unless the day's evidence genuinely crosses their scopes. Tomi alone writes the manuscripts. Place substantive proposals in separate Markdown files under `research/drafts/` and link them from the report. Report proofreading suggestions separately unless Tomi explicitly authorizes corrections to the specific file and passage in the current task. Check whether repo implementation/documentation is drifting from the relevant manuscript's theoretical and methodological claims.

Pay special attention to category errors the project already guards against, including treating graph centrality as a nodal point, sentiment as antagonism, embedding similarity as ideological identity, model confidence as substantive validity, or codebook/context material as source evidence.

## Required report structure

Use a compact but substantial structure such as:

- title/date and publication-safety statement;
- high-signal developments across the four public repos;
- theory and paper alignment;
- AI26 research/news and discourse-trend watch;
- new scientific literature/methods;
- tooling/interoperability watch when material;
- concrete next actions supported by evidence;
- signal-versus-noise summary.

The report should identify changes since the previous report when possible rather than merely repeating static project descriptions.

## Public-safety rules

The report is public. Never include row-level research data, private source/watch lists, private configuration, credentials, endpoints, private machine/host information, private installation state, researcher notes, unpublished annotations, or content copied from private corpora.

If a repository problem can only be explained with private operational detail, publish only the sanitized public symptom and keep the diagnostic in the private Hermes log under `LACLAUGPT_PRIVATE_ROOT`.

## Authorization boundary

A daily-report schedule authorizes the read/search/summarize operations required to create or update that day's report and any explicitly included publication-safe source-summary updates. It does **not** by itself authorize fixing arbitrary issues, restarting services, merging PRs, changing deployments, or modifying sibling repositories. Those actions require their own explicit user instruction or scheduled authorization.

If the schedule separately authorizes “check and work on issues”, use `skills/laclaugpt/references/hermes-operations.md` and keep that action scope distinct from the report itself.