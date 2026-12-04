# Ethra — Draft Two: the rewrite

**Ruling of 2026-11-30 (Ainz-sama):** the published site is rife with errors and leaks. Fixing it is
more work than re growing it. The first 54 chapters are archived as **Draft One** and every chapter
is written again — keeping what works, discarding what does not. Ainz-sama completes the remaining
style guides; the Chronicler rebuilds the chapters from them.

---

## 1. What is frozen

`content/story/draft_one/` — immutable, never edited, regenerated only by
`_freeze_draft_one.py` (project root).

| Part | Where | Words |
|---|---|---|
| 54 served splits | `draft_one/chapter-arcN-MM.md` | 248,266 |
| 6 clean umbrella masters | `draft_one/masters/chapter-NN.md` | 234,012 |
| 6 arc landing pages | `draft_one/arcs/arc-NN.md` | 1,862 |
| Split manifest | `draft_one/arcs.json` | — |
| Per-chapter ledger + leak census | `draft_one/MANIFEST.md` | — |

The raw dictation ledgers (`content/story/raw/`, 321,077 words) are **not** archived: they are the
quarry Draft Two draws stone from, not part of the frozen draft.

**Debris found while freezing.** `content/story/chapters/` holds **117 entries: the 54 chapters plus
63 one-off patch scripts** — `remove_arc6_01_debris.py`, `remove_arc6_01_debris_v2.py`,
`fix_multiline_asterisk.py`, `check_arc6_03_asterisks.py`, `p2_arc6_04.py`, `verify_arc6_05.py` and
fifty-eight more. They are harmless to the site (the glob only reads `chapter-arc*.md`) but they are
the fossil record of the patching campaign this rewrite replaces. Proposed: move them to
`ethra_site/QA/patch-history/` when Draft Two begins, so the served directory holds nothing but
chapters again. Not moved yet — that is Ainz-sama's call.

Why this location is safe: `server.py:459` globs `content/story/chapters/chapter-arc*.md`
**non-recursively**. A sibling folder is invisible to the site, so Draft One can sit inside the
project without the live pages changing at all.

## 2. Draft Two lives in the same place

New chapters are authored into the umbrella masters and published through the existing pipeline — no
server or template change needed. One chapter at a time, in order; the site stays live throughout and
each published chapter simply replaces its Draft One namesake.

```
content/story/chapter-NN.md          author here (clean prose, binding guides obeyed)
content/story/arcs.json              titles / sub_titles / split_anchors for that arc
python regenerate_chapters.py --check    stage + diff, touches nothing
python regenerate_chapters.py            stage, verify counts, swap; old splits -> backups/splits-<ts>/
```

The script refuses to swap if the staged file count for an arc disagrees with the manifest, so a bad
split cannot silently destroy content.

## 3. Per-chapter protocol

1. Read the binding guides for every race on the page — not the Draft One chapter first, or its
   phrasing anchors the rewrite.
2. Read the scene in `content/story/raw/` for what actually happened. Ainz-sama's dictation is the
   event; Draft One is only one failed attempt at it.
3. Decide, in one line each: what Draft One got right and keeps, what it invented and drops.
4. Write fresh. Director Mode as usual — Ainz-sama directs, corrects or approves, loop until done.
5. Publish, verify (`/api/chapter/<id>` 200 and byte-identical local vs Pages), then hand to
   `ethra-cover-forge` for illustration.

## 4. Measured baseline of what we are leaving

Per arc: I 6 files / 9,102 w · II 6 / 22,017 · III 5 / 38,073 · IV 6 / 59,299 · V **22 / 39,632** ·
VI 5 / 66,165 · VII 4 / 13,978.

- **12 files are under 1,000 words** (thinnest: `arc7-04` 506 w, `arc5-08` 524, `arc5-15` 535) —
  scene fragments published as chapters, while Arc VI ships five files of ~13,000 words each. The
  shape of the book is uneven before a single sentence is judged.
- **Mechanical sweep is nearly clean: 37 flags in 248,266 words**, markup balanced, no mojibake.
  Which is itself the finding — the faults Ainz-sama is seeing are *semantic*, and a pattern cannot
  catch them: canon that contradicts the binding guides, voice that drifts, interiority that explains
  instead of dramatizing. Rewriting is the only tool that reaches them.
- Worst mechanical offenders, for the record: `arc5-06` seven occurrences of **"AOE"** used as
  in-world prose ("their AOE fields shimmering around them like heat haze"), plus scattered modern
  idiom inside speech ("Okay. Summon the spear, sit on the throne, and appear regal", "Is he going to
  be okay?") and AI tics ("For a heartbeat", "A beat, thoughtful as falling leaves", "The air
  thickened").

## 5. Canon conflicts to settle before Arc I is written

Draft Two must not inherit these; each is a decision, not a fix.

| # | Conflict | Both sides |
|---|---|---|
| 1 | **Wengari lifespan.** Binding guide (2026-11-29): 100–120 in ideal conditions, most under 80, exceptions Motted and Bright Paws. Draft One: "a lifespan of **50-70 years** is typical", and hands the 100–120 figure to the **Pyrinae** instead (`chapters/chapter-arc1-02.md:126`, same text in `raw/chapter-01.md:179` and master `chapter-01.md:292`). | guide governs → rewrite |
| 2 | **Uthgard IX at 473 years** explained as "residual Convergence energy in the royal bloodline" (`arc1-02:129`). The guide's longevity exceptions are Motted/Bright Paws, not Convergence residue. | needs ruling |
| 3 | **Tyrant chronology.** Ledger 5,000/3,900/2,800/1,700/500 years ago (matches its own "1,092 years = four Crimson Tides") vs `world/history.md:14-19` 4,500/4,000/3,000/1,800/1,000. Published prose sides with the ledger ("five thousand years ago", "five hundred years ago"). | needs ruling |
| 4 | **Tide arithmetic.** 1,092 ≠ 4 × 217 (= 868); 1,092 implies a 273-year Tide. | needs ruling |
| 5 | **"Every Tyrant was a White Dawn"** (`arc3` Varek) omits Crr'zzak the Chi'Thak. Bias, or slip? | needs ruling |
| 6 | **Empire and language.** The guide lays Rome/provinces/Africa/Germany/Russia analogues and a Latin cadence for Styxian speech. Draft One has none of it — no provincial structure, plain modern English throughout. | rewrite target |

## 6. Style guide ledger (Ainz-sama's half; copied from the binding file)

| # | Race | Status |
|---|---|---|
| 1 | Wengari | received 2026-11-29 |
| 2 | Veylar | pending |
| 3 | Pyrinae | pending |
| 4 | Humman | pending |
| 5 | Dragari | pending |
| 6 | Threx | pending |
| 7 | Chi'Thak | pending |

Draft Two begins at Arc I once the guides it needs are in hand.

**Measured reach of each guide across Draft One** (full per-chapter worklist in
`draft_one/MANIFEST.md`):

| Race | Guide | Chapters | Mentions | Where it concentrates |
|---|---|---|---|---|
| Wengari | received | 49 | 663 | everywhere — Arc I–VII |
| Humman | pending | 44 | 372 | Arc V–VI heaviest |
| Pyrinae | pending | 36 | 329 | Arc III–IV, VI |
| Veylar | pending | 23 | 128 | `arc2-06` (28), `arc6-03` (26), `arc6-05` |
| Threx | pending | 16 | 60 | `arc6-03` (24), Arc II |
| Chi'Thak | pending | 11 | 16 | scattered, `arc4-01` |
| Dragari | pending | 10 | 37 | `arc4-06` (7), Arc VI |

Only **2 of 54** chapters name no guided race (`arc5-21`, `arc7-04`).

**Sequencing this suggests:** Arc I touches Veylar **once** (`arc1-04`, a single mention), so with the
Wengari guide already in hand the rewrite can begin at Arc I without waiting — and Veylar, Humman and
Pyrinae are the three guides worth writing first, in that order, since Arc II leans on Veylar and the
long middle of the book on Humman and Pyrinae. Threx, Chi'Thak and Dragari can arrive later; their
weight sits in Arc VI.

## 7. Open questions for Ainz-sama

1. Draft One remains readable on the live site while we rewrite, or is it pulled and the shelf shows
   only what Draft Two has replaced?
2. Rewrite order — arc I → VII as they stand, or start where the disease is worst (Arc V: 22
   fragments, 39,632 words)?
3. Keep the seven-arc shape, or re-arc the book now that the fragments can be regrouped?
4. Target length per chapter, so the rewrites land even this time.
