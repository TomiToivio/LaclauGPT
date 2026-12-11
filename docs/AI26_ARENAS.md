# AI26 arena definitions and assignment rules (v1)

**Contract:** [`schemas/ai26_arena_v1.json`](../schemas/ai26_arena_v1.json) ·
**Fixtures:** [`fixtures/cross_module/ai26_arena_v1.json`](../fixtures/cross_module/ai26_arena_v1.json) ·
**Gate:** `python scripts/verify_ai26_arena_contract.py` ·
**Issue:** #214 · **Supersedes:** the informal arena lists in the collection codebook.

AI26 studies ideological contestation over AI across three global arenas. Former FI27 is a
Finnish sampling stream *inside* AI26, not a fourth arena; Finnish material is prioritised,
especially in the parliamentary and grassroots arenas (Collection #666). AI is the only current
empirical topic; other paradigm shifts (NHI, PSI) may be added later when politically salient,
subject to a documented sampling design.

## 1. The arenas

| Arena | Definition | Examples (sampling sources, not classifications) |
|---|---|---|
| **elite** | Global ideological leaders and influential public voices in AI discourse: researchers, intellectuals, entrepreneurs, CEOs, and the organizations and corporations through which they articulate AI-related political projects. | Gebru, Musk, Andreessen, Yudkowsky; OpenAI, MIRI, DAIR |
| **parliamentary** | Public roles and institutions within parliamentary democracy and its wider political public sphere: politicians, officials, researchers and media representatives *acting in those roles*, plus parliaments, governments, universities, parties and media organizations. | speeches, policy documents, institutional statements, political journalism, expert contributions |
| **grassroots** | Ordinary citizens not acting in a public role, including grassroots participants in public discussion and collective mobilization. | public discussions, protest hashtags, citizen campaigns, movement participation |

The examples identify possible sampling sources. They are **not** ideological classifications, and
an arena is **not** an identity.

## 2. Assignment rules

1. **Context and role, not identity.** Arena describes the context and role of a *contribution*.
   The same researcher may be elite in one text and parliamentary in a hearing transcript.
2. **Multiple arenas are allowed.** A record may carry two or more arenas when the evidence
   supports both; `["parliamentary", "elite"]` is a normal value, not a coding error.
3. **Unknown is a value.** When the context cannot be established, `unknown` is recorded and
   counted separately. It is never defaulted to the platform's typical arena, the author's
   occupation, or the study's Finnish stream.
4. **Evidence is required.** Every assignment carries what it rests on (document type, institutional
   context, thread context). Collection discovery metadata is a *cue*, not evidence of ideology.
5. **Never derived from** the actor's identity, the platform, or a hashtag. A hashtag is a
   discovery term; `#stopAI` is not a formation and not an ideology label.
6. **No blanket rule for organizations.** An influential protest organization's official account
   may be **elite** (institutional voice, leadership, national campaign line) or **grassroots**
   organizational discourse, depending on role and discourse. The case record says which and why.

## 3. Five separate dimensions

| Dimension | Recorded per | Never inferred from |
|---|---|---|
| `arena` | contribution | author, platform, hashtag |
| `geography` | record | arena, platform, language |
| `language` | record | arena, platform, country |
| `actor_type` | contribution (role at the time) | arena, biography |
| `ai_relevance` | record, by the existing relevance gate | arena, actor prominence |

Keeping these apart is what lets a Finnish parliamentary speech be *parliamentary* + *fi* + *fi* +
*fi* + relevant, without any of those five facts standing in for another.

## 4. Grassroots safeguards

- **Anonymise ordinary participants** in analysis and publication; exclude identifying details
  (handles, names, URLs, searchable quotations).
- **Raw identifiers** may live only in authorized restricted storage, and only where retention is
  justified.
- **Relevance gate before substantive analysis.** Off-topic grassroots material is excluded by the
  existing gate *before* analysis; ambiguous cases are retained for review. The exclusion reason is
  recorded, and the arena and the record survive — exclusion is not deletion.
- **No identity inference.** Do not link pseudonyms to real names, do not infer private individuals'
  identities, and do not treat public role-holders and private participants as the same kind of
  subject.
- **Re-identification risk** from searchable quotations is assessed before publication.

## 5. Cross-module binding

| Module | Where it reads this contract | What it may not do |
|---|---|---|
| Collection | `configs/studies/ai26.collection-codebook.yaml` (`arenas`; plural ids `elites`/`grassroots`/`parliamentary`) | turn discovery metadata into an ideology label; default unknown; relabel history |
| Analysis | its codebook and record metadata | assign an arena from author or platform; drop `unknown` from denominators |
| Visualization | project config and labels | derive an arena from a handle, platform or author name |

Plural (`elites`) and singular (`elite`) spellings refer to the same arena; the mapping lives here
so that a future rename is a versioned change with one place to make it.

## 6. What this does not change

- **TOMI-LOCKED** scientific steps, prompts and definitions: untouched. This is a vocabulary and
  assignment contract, not an analytical method.
- **No manuscript edits.** Any wording that belongs in the paper is proposed separately.
- **No bulk relabelling or migration.** Existing arena assignments stay as they are; `unknown` and
  multi-arena values remain valid.
- **Text-only, EP24 isolation** continue unchanged.

## 7. Changing the contract

Bump `version` in the schema, add a synthetic case that demonstrates the change, and run
`python scripts/verify_ai26_arena_contract.py`. Additive changes are preferred; a change to a
definition requires the cross-module PRs to land together, because a vocabulary that differs
between Collection, Analysis and Visualization is how a sampling decision becomes an analytical
claim by accident.
