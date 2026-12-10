# CANONICAL_VERSIONS.md — Ethra Chapter Cover Illustrations

> ## 2026-08-23 RULING (Ainz-sama): LIVE IS CANONICAL
> When disk, ledger, live server, and memory disagree, the LIVE server state is the truth.
> Applied this turn: supercontinent map series canonical = what is live (template references
> `map-supercontinent-v2.png`; disk holds v1–v4 only). The `v186` lock below and the
> 2026-08-22 "v190 sync" claim are DEMOTED to historical claims (files absent on disk;
> live server 404s both). Do NOT rebuild toward v186/v190. Before any new map work,
> re-baseline this ledger from the live state in the same turn.

> Last updated: 2026-08-23
> Maintained by: Mare Bello Fiore (Guardian of the Sixth Floor)
> Authority: this file is the single source of truth for which illustration
> version is currently shipped as a chapter cover on the Ethra site.
> Updated on lock-in. Source-of-truth precedence: this file → chapter-md
> → arc-XX.md → memory ledger. If they disagree, this file wins.

---

## Site Asset — Supercontinent Map (Bestiary landing)

| Asset                         | Status      | Canonical filename                       | Bytes     | SHA-256 (prefix) | Locked |
|-------------------------------|-------------|------------------------------------------|-----------|------------------|--------|
| Ethra vector SVG (5-biome canonical, self-authored) | 🟡 PATCHED v2 (pending Ainz verdict) | `~/Downloads/Ethra_current.svg` (+ `Ethra_viewer.html`) | 243,613 | `36a35a3d…`       | 2026-07-11 (verdict pending — Ainz to choose accept / iterate / rebuild) |
| Ethra supercontinent panorama (Qwen-Image sepia forge) | 🟡 FORGED v1 | `map-supercontinent-v1.png` (+`.jpg`,`.webp`) | 3,609,119 | `45639e8c…`       | 2026-06-29 (pending Ainz verdict) |

**Latest vector-SVG v2 patches (2026-07-11)**:
- Marine label added to `<g id="region-labels">` at viewBox (1517.9, 43). All 5 region names now present.
- Twin-suns emitted as small disc + smaller disc with combined label "Steadfast · Flicker" (top-right corner, viewBox (2026.56, 38)).
- **Compass rose patch did NOT land** in the on-disk file: `<g id="compass">` group is absent. Reseed required before Ainz verdict — possibly an out-of-band editor overrode the patch.
- `Ethra_viewer.html` is inlined-SVG mirror at 250,493 bytes (`46d488ea…`). 11 layer toggles wired; Show All / Hide All / Biomes-Only buttons functional.

Forge prompt + iteration log: `static/images/map-supercontinent-v1-PROMPT-RECORD.md`.

Drift trade-off acknowledged (v1 of 3 iteration budget): Qwen-Image 2.0 produced
sepia-tonal composition with partial label drift (`compass rose` → `compass nose`;
region cartouches fragmented). Forging stops at v1 per session budget. Ainz may
(a) accept v1 and proceed, (b) request a fresh forge with different anchor,
or (c) composite a parchment background onto a structurally-cleaner base map.

Reusable for future culture/society city-pin overlay (see Phase 5 of the
Bestiary plan). Coordinate data lives at `static/data/map-coordinates.json`.

## Mapping rule
- For chapter `arc{X}-{YY}`:
  - If `chapter-arc{X}-{YY}-v{N}.png` is listed → that {N} is canonical.
  - Otherwise `chapter-arc{X}-{YY}.png` (unversioned) is canonical.
- A version is canonical **only** when the bytes on disk match the
  recorded size and Ainz-sama has approved it.
- Superseded versions (v1..v(N-1)) are **moved to the misc archive**
  `archive/images-of-ethra/` once the successor passes self-audit and
  ships (Ainz archive ruling, 2026-08-25, superseding the earlier
  delete-on-successor bloat ruling of the same day). Each archived file
  is annotated in `archive/images-of-ethra/README.md` for possible
  re-use. The archive is never served and never baked into the Pages
  mirror. Git history retains the bytes and is purged only on Ainz's
  explicit order.

---

## Arc 1 — Threshold of Stars

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc1-01 | The Prodigal Son (Draft Two) | 🟡 **pending v6** — reforged 2026-12-04. v3 illustrated "Through the Long Dry", a beat Draft Two deleted. v6 = the ragged figure entering Styxian at the east gate, four unlit rune-glass pillars beyond, exactly two suns low at the left, backlit silhouette from behind. Self-audit trail: v4 rejected (faint tiger-striping on haunch/tail — Bright Paws are unmarked), v5 rejected (striping worse despite ban; hence the silhouette strategy), v6 clean. Awaiting Ainz-sama's verdict; **site serves v6** | `chapter-arc1-01-v6.png` | 2,168,377 | — |
| arc1-02 | Reunion at the Gates (Draft Two) | 🟡 **pending v8** — reforged 2026-12-04. v4 illustrated "The Chamber" (Kyre-carved bronze doors), a scene Draft Two deleted. v8 = the cliffhanger beat: the tallest Wengari standing still with a hard-light staff, one guard down and one kneeling with a lowered spear, a small **upright** Shadow Paw cub at his feet, the gate arch, exactly two suns low left. Self-audit trail: v5 rejected (cub collapsed to a quadruped house-kitten), v6 rejected (upright cub but three suns), v7 rejected (three suns again), v8 clean. Awaiting Ainz-sama's verdict; **site serves v8** | `chapter-arc1-02-v8.png` | 2,227,196 | — |
| arc1-03 | Reunion (Draft Two) | ✅ **LOCKED v10** (Ainz-sama 2026-12-08: *"EXCELLENT WORK!! I Love the new images, lock that as the standard"*) — v10 = the morphology reforge (seed 20261209, sha `1A107ED4`): the father-and-son duel with **Ajani a tawny liger taller and broader than Uthgard (a full-maned lion)**, both full-grown adults, per style guide A26. Superseded v4 (the throne, morphology reference) / v8 / v9 → archive. Trail: v4 "The Pact"; v5–v7 rejected; v8 clean on 2512; v9 the first duel on Turbo; v10 the morphology lock | `chapter-arc1-03-v10.png` | 2,118,091 | Qwen-Image-2.1-Turbo |
| arc1-04 | The Missing Heir (Draft Two) | 🟡 **pending v3** — reforged 2026-12-05. The chapter is an absence, so the cover is the absence: the **vacant throne** on its dais, seat plainly empty, one shaft of light on the empty seat, empty rows, exactly two suns, **no figures at all** (a deliberate re-anchor off the multi-figure scenes that trigger the Plains-Indian attractor). Trail: first forge rejected (banners + upholstered seats); the same drift returned twice, so the banners in v3 are recorded as a **waive** (canon-neutral decor, model prior immovable). NOTE: a tracked pre-Mare `chapter-arc1-04-v2.png` (R20 baseline `ebbd6a8`) was accidentally overwritten by an early forge and **restored via `git checkout`**; this forge occupies the free v3 slot. Awaiting Ainz-sama's verdict; **site serves v3** | `chapter-arc1-04-v3.png` | 2,199,753 | Qwen-Image-2512-GGUF |
| arc1-05 | My Son, You're Back (Draft Two) | ✅ **LOCKED v7** (Ainz-sama 2026-12-08: *"lock that as the standard"*) — v7 = the morphology reforge (seed 20261211, sha `D91C8432`): the imperial-chamber embrace with **Uthgard IX a crowned full-maned LION** and **Ajani a tawny liger held close**, both full-grown adults, per style guide A26. v6 (seed 20261210) rejected on self-audit (human-king prior). Superseded v5 (+ v6) → archive; the unversioned base `chapter-arc1-05.png` (the cavern) RESERVED for reuse per Ainz-sama. Trail: v1–v4 rejected on 2512 (bonnet/feathers, scaled serpent ×4, human hand, photoreal); v5 the first Turbo embrace (a tiger + a kitten); v7 the morphology lock | `chapter-arc1-05-v7.png` | 2,448,154 | Qwen-Image-2.1-Turbo |
| arc1-06 | The Families Move (Draft Two) | ✅ **LOCKED v3** (Ainz-sama 2026-12-10: *"ch6 is very good"*) — first Mare cover forged 2026-12-09 on `Qwen-Image-2.1-Turbo` via the REST press, one pass, seed 20261212, sha `293505842df14176`. The beacon summoning: Raja from behind, the elite arm-bracelet blazing as the sole light, the Ears and the Eyes as silhouettes in the slum shack. Self-audit: beat + anatomy clean; style note — darker chiaroscuro than the flat sepia house norm, accepted with the lock. Pre-Mare `v2` superseded → archive | `chapter-arc1-06-v3.png` | 1,936,850 | Qwen-Image-2.1-Turbo |
| arc1-07 | A New Sun Must Rise | ✅ **LOCKED v2** (Ainz-sama 2026-12-10: *"chapter 7 cover is good now"*) — v1 REJECTED by verdict 2026-12-10: *"ch7 needs to be uthgard in there not ajani, so a lion not a liger in the picture"* (v1 = the heir's presentation, Ajani the liger crowned in the old regalia; the morphology law A26 makes Uthgard a true maned lion). v2 (seed 20261213, sha `a1770480beca1fc4`, 2,428,367 B) = the reigning sun: Uthgard in black chitin ceremonial armor with gold-silver motifs + coat of arms, bare-headed (the crown passed to the prince), three-quarter from behind at the packed Ludus; cubs heaved on shoulders + pillars in floor sockets (v1's two drifts fixed); notes: ray-burst suns (standing temper), one corner crowd figure with feather ornaments. v1 → archive (move pending approval — the git mv hit the shell guard) | `chapter-arc1-07-v2.png` | 2,428,367 | Qwen-Image-2.1-Turbo |
| arc1-08 | The Might of the Wengari | 🟡 **pending v1** — forged 2026-12-10 on Turbo, seed 20261214, sha `ab91faf35695fcf0`, 2,329,770 B. The titlesake beat: Uthgard the lion impaling the radiant golden spear into the Ludus floor, cracks radiating from his hind paws, the packed bowl beyond; single-subject discipline (the twelve-guard ring weighed and waived — a canon-fixed count the counting doctrine cannot hold). Self-audit: subject + beat hold, bare-headed, two suns; note: ray-burst suns. Awaiting verdict; **site serves v1** | `chapter-arc1-08-v1.png` | 2,329,770 | Qwen-Image-2.1-Turbo |
| arc1-09 | Aftermath | 🟡 **pending v3** — v1 REJECTED by verdict 2026-12-10: *"ajani reads as a tiger not a liger, and hes naked, he should be dressed as well"*; v2 (seed 20261219, sha `578e85cac98d8406`) cured species + clothing but the hide rendered smooth gold and the reliefs stayed human-ish; v3 (seed 20261222, sha `88e992725719af47`, 2,431,945 B) = the clothed upright pale-gold liger at the door, reliefs restated feline — notes: relief figures keep feather crowns (third strike on that region, ask routed), their weapons read unclear, the hide smooth gold across two seeds (ch10 v3 / ch11 v2 carry stripes; a v4 is one strike away), tail hidden, mist faint. v1+v2 → archive. Awaiting verdict; **site serves v3** | `chapter-arc1-09-v3.png` | 2,431,945 | Qwen-Image-2.1-Turbo |
| arc1-10 | The White Thing | 🟡 **pending v3** — v1 rejected at self-audit (liger on all fours, the ch3 v3 class); v2 (seed 20261218, `2b3e1d45bd7d8dba`) cured the posture; v2 REJECTED by verdict 2026-12-10: *"on chapter X he is again naked and a tiger"*; v3 (seed 20261220, sha `9a3137ee419318d9`, 2,370,301 B) = the chamber as landscape with the clothed upright pale-gold liger (ringed tail, faint rump stripes) beside the perfect lion. v1+v2 → archive. Awaiting verdict; **site serves v3** | `chapter-arc1-10-v3.png` | 2,370,301 | Qwen-Image-2.1-Turbo |
| arc1-11 | A New Thing | 🟡 **pending v2** — v1 REJECTED by verdict 2026-12-10: *"on chapter XI he is again a tiger, not a wengari"*; v2 (seed 20261221, sha `e82e6748ac639122`, 2,676,737 B) = the naming beat with Ajani kneeling upright like a man — clothed (sash, belt, wraps), furred hands, flowers in fur and floor, the bloom closing behind; notes: facial stripes medium-bold, one frontal face (permitted). v1 → archive. Awaiting verdict; **site serves v2** | `chapter-arc1-11-v2.png` | 2,676,737 | Qwen-Image-2.1-Turbo |

## Arc 2 — The Bone-Colored Peace

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc2-01 | (TBD) | 🟡 pre-Mare history | `chapter-arc2-01-v3.png` | — | pre-2026-06 |
| arc2-02 | (TBD) | 🟡 pre-Mare history | `chapter-arc2-02.png` | — | pre-2026-06 |
| arc2-03 | (TBD) | 🟡 pre-Mare history | `chapter-arc2-03.png` | — | pre-2026-06 |
| arc2-04 | The Tree's Judgment | 🟡 pending v6 (doctrine reforge of lizard-men v4; kneeling tiger woman + Seris from behind, Ajani sole frontal face; v5 rejected quadruped; awaiting Ainz verdict; site serves v6) | `chapter-arc2-04-v6.png` | 7,054,970 | **2026-08-24** |
| arc2-05 | The Hydromancer | 🟡 pending v7 (v6 REJECTED by Ainz stop-order: Pyrinae are canon reptilian — ochre/copper scales, heat pits, thick tail per bestiary §2; v7 matches pyrinae-v2 lineage; awaiting Ainz verdict; site serves v7) | `chapter-arc2-05-v7.png` | 7,015,728 | **2026-08-24** |
| arc2-06 | (TBD) | 🟡 pre-Mare history | `chapter-arc2-06.png` | — | pre-2026-06 |

## Arc 3 — The Slow Burn

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc3-01 | The Arena | 🟡 pending v4 (doctrine reforge of gorilla-musculature v2; sundown answer, lean king frontal, Seris back-view; v3 rejected for STYX text label; awaiting Ainz verdict; site serves v4) | `chapter-arc3-01-v4.png` | 6,514,097 | **2026-08-24** |
| arc3-02 | (TBD) | 🟡 pre-Mare history | `chapter-arc3-02.png` | — | 2026-06-16 |
| arc3-03 | The Fire Feet | 🟡 pending v4 (doctrine reforge of two-tails v3; lone king on dais, green claw-fire, one tail, back view; awaiting Ainz verdict; site serves v4) | `chapter-arc3-03-v4.png` | 7,305,842 | **2026-08-24** |
| arc3-04 | (TBD) | 🟡 pre-Mare history | `chapter-arc3-04.png` | — | 2026-06-16 |
| arc3-05 | (TBD) | 🟡 pre-Mare history | `chapter-arc3-05.png` | — | 2026-06-16 |

## Arc 4 — The White Dawn Threshold

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc4-01 | Bureaucracy | 🟡 pending v6 (doctrine reforge of wolf-pup v2; throne duo from behind, empty hall; v3-v5 rejected: human elders / quadruped Sylva; awaiting Ainz verdict; site serves v6) | `chapter-arc4-01-v6.png` | 7,357,449 | **2026-08-24** |
| arc4-02 | The Caravans | ✅ LOCKED v1 | `chapter-arc4-02.png` | — | 2026-06 |
| arc4-03 | The Pyrinae Accord | ✅ LOCKED v1 | `chapter-arc4-03.png` | — | 2026-06 |
| arc4-04 | The Humman Delegation | 🟡 pending v3 (doctrine reforge of monkey-crowd v2; Ajani+T'van backs, white cloak, scroll, empty plaza; awaiting Ainz verdict; site serves v3) | `chapter-arc4-04-v3.png` | 6,724,675 | **2026-08-24** |
| arc4-05 | The Gifts | 🟡 pending v9 (doctrine reforge of human-hands v8; rooftop sunset, lion + panther girl backs; awaiting Ainz verdict; site serves v9) | `chapter-arc4-05-v9.png` | 6,421,411 | **2026-08-24** |
| arc4-06 | Aftermath | 🟡 pending v5 (doctrine reforge of human-hands v4; solo water hole, green sphere over paw, grimoire at chest; awaiting Ainz verdict; site serves v5) | `chapter-arc4-06-v5.png` | 6,694,840 | **2026-08-24** |

## Arc 5 — The Great War

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc5-01 | War Drums | ✅ LOCKED v3 — approved by Ainz 2026-08-24 (doctrine demo; doctrine green-lit for the 13-cover reforge queue) | `chapter-arc5-01-v3.png` | 6,771,866 | **2026-08-24** |
| arc5-02 | The First Battle | 🟡 In progress | — | — | — |
| arc5-03 | (TBD) | ⏳ Not yet forged | — | — | — |
| arc5-04 | (TBD) | ⏳ Not yet forged | — | — | — |
| arc5-05 | The Second Shot | ✅ LOCKED v2 | `chapter-arc5-05-v2.png` | 1,702,387 | **2026-06-29** |
| arc5-11 | The War Becomes Worse | 🟡 pending v102 (doctrine reforge of quadruped-tiger v101; backs/¾ + one bowed face + furred paws; awaiting Ainz verdict; site serves v102) | `chapter-arc5-11-v102.png` | 7,340,972 | **2026-08-24** |
| arc5-19 | Ajani Throws The Spear | 🟡 pending v5 (doctrine reforge of kaiju v4 per queue green light; solo chant beat, golden wings, no creature; awaiting Ainz verdict; site serves v5) | `chapter-arc5-19-v5.png` | 6,354,572 | **2026-08-24** |
| arc5-22 | The White Dawn Wakes | 🟡 pending v7 (doctrine reforge of sticker-scorpions v1; Kira + Pearl/Black Fire/Red Fire grounded on rampart; supersedes LOCKED v1 per queue green light; awaiting Ainz verdict; site serves v7) | `chapter-arc5-22-v7.png` | 6,448,227 | **2026-08-24** |

### Emblematic medallion slots (Arc 5 timeline UI)
| Slot | Ch | Mirror | Canonical version |
|------|----|----|----|
| 05:25 | arc5-ch01 | `arc5-med-arc5-ch01-v3.png` | v3 LOCKED (mirror of locked cover; probe priority picks v3) |
| 08:15 | arc5-ch05 | `arc5-med-arc5-ch05-v2.png` | v2 LOCKED |
| 09:45 | arc5-ch11 | `arc5-med-arc5-ch11-v101.png` | v101 LOCKED |
| 12:02 | arc5-ch19 | `arc5-med-arc5-ch19-v4.png` | v4 LOCKED |
| 12:06 | arc5-ch22 | `arc5-med-arc5-ch22-v1.png` | v1 LOCKED |

## Arc 7 — The Grand Festival

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc7-01 | The Birth of the Festival | ✅ LOCKED [2026-08-25] — Ainz verdict: "the V10 image was already approved" (landscape-only Wurms' Rest — colossal ancient arch + several colossal coiled snow wurms in pale blue-white glow, breath-mist, no figures; chosen via Ainz's pre-authorized fallback after v5–v9 kept struggling with the company; v8 full-company PASS and v9 hierarchy attempt archived; Ainz height hierarchy for any future re-forge recorded in v10 sidecar) | `chapter-arc7-01-v10.png` | 6,511,367 | 2026-08-25 |
| arc7-03 | The Ancient one | 🟡 pending v9 [2026-09-04] — v8 + Ainz pixel-edit (bald crown dissolved into coil hatch, no regeneration); band byte-identical (crop outside patch), css v41 unchanged | `chapter-arc7-03-v9.png` | 6,763,680 | 2026-09-04 |
| arc7-02 | Whitey | ✅ LOCKED v4 [2026-08-26] — Ainz verdict: "lock it" (Whitey, white royal snow wurm with faint golden hue and dimming glow, curled around exactly three pale golden eggs; gold-green sand wurm tending her; natural ice cavern; sepia ink + palest cold tint; no figures. v1–v3 self-audit drifts archived: built dome / live insects / full blue wash / sparse legs / gothic arches / four eggs) | `chapter-arc7-02-v4.png` | 6,380,545 | 2026-08-26 |

## Arc 6 — Aftermath & The Road

| Chapter | Title | Status | Canonical filename | Bytes | Locked |
|---------|-------|--------|--------------------|-------|--------|
| arc6-01 | The Cost | ✅ LOCKED v5 — approved by Ainz 2026-08-24 | `chapter-arc6-01-v5.png` | 4,704,553 | v1 2026-08-23 (drift: kitten + human Yvaria); v2 2026-08-24 (drift: metal hospital bed + wall panel + nude sphynx Yvaria); v3 2026-08-24 (Ainz: Ajani good, Yvaria reads male/maned — wrong species); v4 2026-08-24 Yvaria redrawn as canon Mottled Paw female jaguar (Ainz: much better, but scorpions too small); v5 2026-08-24 scorpions enlarged to arm-length "living pauldrons" per canon (Black Fire 2 m / Red Fire 1.8 m), Ajani + Yvaria held from v4; self-audit PASS, minor note: 2nd window elder rendered spotted instead of lioness (background, no canon conflict) (sidecars v1–v5) |
| arc6-02 | Rebuilding | ✅ LOCKED v3 (Ainz approved 2026-08-24: "i like all of them except arc6-03-v1") | `chapter-arc6-02-v3.png` | 7,370,191 | v1 2026-08-24 (drift: human hands on Elyra); v2 (hands fixed, but boots + alert scorpions); v3 2026-08-24 shipped 🟡 (furred paws on both figures, scorpions black+rust-red at his feet on the dais, twin suns standing; waived: scorpions alert not asleep — model refused sleep posture 3×) |
| arc6-03 | The Vision | ✅ LOCKED v3 (Ainz approved 2026-08-24: "much better!!, lock that one in") | `chapter-arc6-03-v3.png` | 4,267,684 | v1 2026-08-24 (Ainz: doesn't like it — medium two-shot failed to read: blossom looked like a hanging lamp, roots like lightning, L'vat like a beetle-monk); v2 shipped 🟡 wide sanctum but L'vat still insectoid (Ainz corrective: "L'Vat isnt an insect… hes sort of a fungi entity per cannon"); v3 2026-08-24 FUNGAL reforge — L'vat as woven-mycelium being with dark lustrous fungal caps + green-gold Deep-glow, insectoid vocabulary ("chitin", "multifaceted eyes") banned from prompts per new species doctrine; composition held from v2 (colossal root-pillars, enormous blossom + amber pool, pale green root-light, Ajani from behind paw raised). |
| arc6-04 | The Road Begins | ✅ LOCKED v2 (Ainz approved 2026-08-24: "i like all of them except arc6-03-v1") | `chapter-arc6-04-v2.png` | 7,021,689 | v1 2026-08-24 (drift: Kira nude — clothing set omitted); v2 shipped 🟡 (Kira clad in Shadow Paw training gear, Pearl + saber present; Cefiro back-view with sun seal; Nikolai massive frontal; glacier gate + snowfall). Palette: palest cold tint over sepia — conservative answer to the winter-palette ruling, Ainz verdict settles. |
| arc6-05 | Epilogue | ✅ LOCKED v1 (Ainz approved 2026-08-24: "i like all of them except arc6-03-v1") | `chapter-arc6-05-v1.png` | 7,001,316 | v1 2026-08-24: wide landscape — rebuilt gate in scarred walls (embers smoking), Humman delegation from behind leading three saddled green-plumed cargo birds, memorial pillar beyond the arch, twin suns standing, banners. No faces. |

Arc 6 pre-forge scrub (2026-08-23, commit 0cd5006): umbrella `chapter-06.md` + slices meta-scrubbed — Ch 4 planning-bleed stripped; Ch 1 quadruple-stacked opening drafts deduplicated (~12 KB) to the canonical flow; Seris "executed by Mekhmed" draft error corrected to canon (Lena missing). Umbrella snapshot preserved at `chapter-06.md.bak.before_pass1`.

---

## Lock-in cadence (universal)

```
1. PNG exists on disk at canonical filename with verified bytes/sha.
2. Ainz-sama approves ("Much better !!!!" / "Lock in vN").
3. This file's row added/updated.
4. MEMORY.md "Arc ledger" block updated.
5. (Optional) regenerate webp/jpg variants per universal checklist.
6. (Optional) regenerate thumbnails per universal checklist.
7. Move superseded v1..v(N-1) PNGs/WebPs/JPGs (+ their sidecars) to
   `archive/images-of-ethra/` and annotate them in the archive README
   (archive ruling 2026-08-25); this ledger + README are the record.
```

## Promotion trigger

Promote a new version to canonical **only** when:
- (a) The PNG is on disk and byte-identical across canonical + media-mirror.
- (b) Ainz-sama approves with explicit lock-in instruction.
- (c) This file is updated in the SAME work block as the lock-in.
| crimson-hawk-v1.png | v1 | [2026-08-22] | [sepia-ink bestiary plate matching razor-hare-v2/styx register] | crimson-hawk-v1.png | 1761572 | [53f44afb] | ✅ LOCKED v1 — approved by Aina 2026-08-22 | New Steadfast Desert entry: war-bird, feather-detonation volleys (arc5-01). |
| killer-claw-v1.png | v1 | [2026-08-22] | [sepia-ink bestiary plate matching razor-hare-v2/styx register] | killer-claw-v1.png | 1625829 | [f54350e1] | ✅ LOCKED v1 — approved by Aina 2026-08-22 | New Steadfast Desert entry: suicide raptor rigged with rune-bomb (arc5-01). |
| cargo-bird-v1.png | v1 | [2026-08-22] | [sepia-ink bestiary plate matching razor-hare-v2/styx register] | cargo-bird-v1.png | 1886649 | [b884211e] | ✅ LOCKED v1 — approved by Aina 2026-08-22 | New Rune Belt entry: green-plumed transport bird; gate scene with new Sultan (arc6-02). |
| lament-v2.png | v2 | [2026-08-24] | [sepia-ink bestiary plate; fungal rework of lament.png per Ainz directive] | lament-v2.png | 1720909 | [3667ecc] | 🟡 pending — awaiting Ainz verdict (supersedes lament.png v1 horror-demon drift; rewired lament.md/threx.md/bestiary.md/map json; chithak map portrait bug fixed same commit) | Lament Threx species portrait: fungal entity — mushroom-cap cowl, shelf-fungi shoulders, mycelial robe, featureless mask + two glowing eyes, clawless. |
| thunder-wasp-v1.png | v1 | [2026-08-25] | [sepia-ink bestiary plate matching crimson-hawk-v1 register] | thunder-wasp-v1.png | 1616842 | [76d0686] | ✅ LOCKED [2026-08-25] — Ainz verdict: "Both images are fine" | New Underground entry: Flicker-attuned parasitoid swarm wasp; single-specimen field sketch, barbed stinger, veined wings (arc7-02). |
| sand-wurm-v1.png | v1 | [2026-08-25] | [sepia-ink bestiary plate matching crimson-hawk-v1 register] | sand-wurm-v1.png | 1887437 | [76d0686] | ✅ LOCKED [2026-08-25] — Ainz verdict: "Both images are fine" | New Underground entry: legendary ~20 m deep-desert wurm, hundreds of legs, bone-strewn sand, deep-glow hatching (arc7-02). |


---

## Site Behavior — Chronicles Shelf (Round 15)

| Behavior | Status | File | Locked |
|----------|--------|------|--------|
| Tome falls LEFT to first place; all neighbours lean left; switch = replacement animation (FLIP), never full re-drop | ✅ LIVE-VERIFIED 2026-08-23 (fresh fall 3, switches 3→1→5, shelve; zero console errors; ribbon Δx 9.3px) | `ethra_site/templates/index.html` (CSS ~599-614, 777-783; JS `fallenTab`/`flipTabs`/`canonicalSort`/`selectArc`/`shelveAll`) | 2026-08-23 |

Notes: `.lean-r` rule removed; fall zone reserved via `#section-story.reading #arcNav { padding-left: calc(var(--fallw) + 24px) }` (188px desktop / 142px mobile); ribbon grid column 184px/146px under the lying tome. Bug fixed during verification: `fallTome()` strips `lean-l` from the target tab. Mobile behavior code-verified only (browser SDK has no viewport emulation). Supersedes round-9 fall-right geometry in MEMORY.md.

| Ribbon hangs FROM the lying tome (true page marker); banner suns orbit the title | ✅ LIVE-VERIFIED 2026-08-23 (tuck within book span, center Δ ≤9.2px, mark-1 clear of board 14.5px; header Y unclipped, suns animating behind title) | `ethra_site/templates/index.html` (`attachRibbon()`, `.chapter-subnav` reading padding-top 74px, `.header-orbit`/`hdr-orbit` keyframes, `.title-wrap`) | 2026-08-23 |

Round-16 notes: `attachRibbon()` sets inline `margin-top` so the silk's top tucks behind the lying tome (`arcNav.bottom - bw + 12`); shelf `z-index:3` paints board+tome above the silk; cleared on shelve. Header: static `.twin-suns` removed; suns orbit on an 18s elliptical waypoint path (`--orbitR` 210px / 130px mobile), behind the title (z1 vs z2).

| R17: ribbon hangs from tome HEAD edge; domino physics (row slides together, first tome rests on fallen); living planet (supercontinent, oceans, ice, desert, islands, animated drifting clouds) | LIVE-VERIFIED 2026-08-23 (ribbon.left-fallen.left +0.89px arc1 / +2.01px arc3; chain gaps -27..-34px, first-vs-fallen -11.97px; shelve clears margins; wb-surf/wb-clouds animations running; zero console errors) | `ethra_site/templates/index.html` (`attachRibbon()` marginLeft, `.chapter-subnav` justify-self/align-self start, `#section-story.reading #arcNav` nth-child domino transforms, `.wb-svg` planet markup + `wb-drift` keyframes) | 2026-08-23 |

Round-17 notes: ribbon horizontal attach computes `bookLeft = arcNav.left + paddingLeft - tab.offsetHeight` and sets inline margin-left (1:1 after justify-self:start; center alignment had absorbed half the delta). Domino chain: uniform -12deg lean with cumulative translateX -9px per book closes the 10px gaps; first standing book translateX(-38px) rotate(-16deg) rests on the lying tome. Planet: inline SVG in #orrery-world — ocean radial, supercontinent path (landclip-clipped ice cap + southern desert + forest patches), west bay, east islands, shallow-water stroke, blurred cloud bands; surface drifts 90s, clouds 36s (wb-drift -150px wrap with <use x="150"> copies). Declared by Ainz-sama the TRUE FINAL cosmetic edits.

| R18: silk drapes OVER the book's edge (painted in front of the board, fold crease at the crossing); mobile ribbon-to-text gap tightened so the folio is readable on a phone | LIVE-VERIFIED 2026-08-23 (Playwright 480x900: ribbon top -6px above board top, ribbon-to-card gap 6px, card 378px wide; 1280x900: drape -6px; screenshot ribbon_mobile.png shows the fold-over drape and readable folio) | `ethra_site/templates/index.html` (`.chapter-subnav` z-index 4; ::before drape-fold gradient + top chamfer; `attachRibbon()` targetY = navBottom - 6; reading padding-top 44px; reading grid 96px desktop / 56px+10px gap mobile; mobile `.chapter-content .content-card` padding 26px 16px) | 2026-08-23 |

Round-18 notes: the ribbon read as "pasted" because the shelf's z-index 3 painted board+tome ABOVE the silk's tuck, hiding it; now the silk (z4) paints in front of the board's face with its top 6px above the board top, overlapping the lying tome's bottom edge, and the ::before gradient paints light-catch / crease / front-shade / board-lip lines at 0-18px. Mobile dead space came from a 146px ribbon column reserving room for a 40px silk; now 56px + 10px gap. Verification tooling: venv Playwright with real viewport emulation (probe_ribbon.py at workspace root) — the browser SDK still cannot emulate phone widths.

| R19: silk waits as a bare red thread at the tome's edge while the tome is in the air; unfurls only once the tome lies flat (switch path no longer shows the ribbon early) | LIVE-VERIFIED 2026-08-23 (Playwright 480x900, switch 1->3: mid-fall ribbon h=9px sliver at the book edge, settled h=217px top -6px above board; zero console errors; ribbon_midfall.png shows the thread over the moving tome) | `ethra_site/templates/index.html` (`.chapter-subnav.waiting { scale: 1 0.04; animation: none }`; switch path adds waiting + attachRibbon at select, releases at 1080ms with attachRibbon + unfurlRibbon; fresh path clears waiting at the 620ms gate; shelveAll clears waiting) | 2026-08-23 |

Round-19 notes: after R18 put the silk in front of the shelf (z4), the switch path's immediately-visible full ribbon read as "ribbon before the book falls". Now on switch the new panel's ribbon is collapsed to a 4% sliver (a red thread at the tome's edge) until 350ms delay + 700ms fall complete, then re-tucks and unfurls; fresh fall unchanged (panel opacity gate at 620ms, book flat ~700ms).

| R20: ribbon release is LANDING-DRIVEN — transitionend on the fallen tome's transform + sustained-flat rAF fallback (3 consecutive frames) + 1400ms hard timer, token-cancelled by any new selectArc/shelveAll; "flat" is width-relative (box height <= offsetWidth+2), fixing desktop's 1.4s-late release (arc 3 rests at 61px, above the old fixed 60px bar) and mobile's early mid-swing release (overshoot bounce stays under a fixed bar); fresh fall now actually animates (forced reflow between prepend and fallTome); stale unfurl classes cleared on select/shelve | LIVE-VERIFIED 2026-08-23 (probe_sync.py at 480x900 + 1280x900: unfurl 33-52ms after true settle on fresh AND switch paths; sliver 8.6-9.3px while tome airborne; rapid shelve-then-reopen leaves exactly one fallen/one unfurled/no stuck waiting; shelve clean; 0 JS console errors; ribbon_sync_midswitch.png + ribbon_sync_settled.png) | `ethra_site/templates/index.html` (`whenTomeLanded` / `releaseRibbonOnLanding` / `cancelRibbonRelease`; fresh path `void arcNav.offsetHeight`; unfurl cleanup in selectArc+shelveAll) | 2026-08-23 |

Round-20 notes: background subagent (task-0f94520d0e5c) implemented the landing-driven release; Mare hardened and verified. The probe exposed two latent geometry bugs the magic-timeout code hid: (1) the fixed `<60px` flat test NEVER fired on desktop — arc 3 lies at 61px — so the hard timer released the silk 1.4s late; (2) on mobile the overshoot bounce stays under 60px, so a single thin reading could release ~350ms early mid-swing. Width-relative predicate + 3-frame sustained streak fix both. Note: Arc 5 deliberately hides its ribbon (wall-scroll timeline UI, static/arc5_timeline.css) — probes exclude it. Side finding (audit): 56 requests 404 on `arc5-med-*.png` mid-chapter art versions referenced by arc-5 chapter markdowns but absent from static/images.

| R21: GIT REMOTE LIVE — repository pushed to GitHub (https://github.com/magicrulerr-art/ethra.git), branch main = d608a9f (baseline ebbd6a8 + P0/P1-server); the site now has an off-machine backup and rollback point for every future phase | VERIFIED 2026-08-23 (`git ls-remote origin` → refs/heads/main = d608a9f; push ~363 MB completed; working tree clean) | GitHub remote origin (token-auth; token to be rotated per advisory) + all repo files | 2026-08-23 |

Round-21 notes: push unblocked when Ainz-sama delivered the exact PAT in-chat (screenshot OCR had failed earlier). Verified against the GitHub API first, stored via `git credential approve` (BOM-free ASCII input — write_file's UTF-8 BOM corrupts the protocol line; python -c with newline='\n' avoids it), plaintext temp files deleted immediately. STANDING ADVISORY: rotate this PAT (it was pasted in chat and appeared in a desktop screenshot). Rollback for any future break: `git reset --hard d608a9f`.

| R22: P1 DROP-IN LIVE + PUBLIC PAGES MIRROR — (1) cities are now one-file drop-ins: `content/places/<slug>.md` (frontmatter name/kind/biome/x_pct/y_pct/race/faction/region/image/blurb + gazetteer body) drives `/api/places`, `/api/place/<slug>`, pins merged into `/api/map/coordinates`, gold diamonds + gazetteer overlay on the main site, and the canon viewer's dossier layer; six canonical cities migrated. (2) Creature map coordinates moved INTO each creature file's frontmatter (36 files); the JSON creatures array demoted to override-only. (3) GitHub Pages public mirror LIVE at https://magicrulerr-art.github.io/ethra/ — `tools/export_static.py` bakes 119 documents (landing, viewer, every read-only API response, static tree) rooted at `/ethra/`; `.github/workflows/pages.yml` re-bakes + deploys on every push to main | VERIFIED 2026-08-23 (smoke 36/36; probe_p1.py 13/13 against live server; probe_pages.py 11/11 against the PUBLIC Pages URL incl. bestiary diamonds, gazetteer image, viewer dossier; Actions run 32664831864 = success) | commits ef82fbb (P1 content), f4a1387/6351c41/a2044b5 (P1.5 pipeline); adding a city = drop one .md file into content/places/ | 2026-08-23 |

Round-22 notes: configure-pages needs `enablement: true`, and the Pages site itself had to exist first — GITHUB_TOKEN lacks admin to create it, so it was created once via the stored PAT (`build_type: workflow`). Mirror is READ-ONLY by design: `/api/map/upload` is never exported; writing stays on the local Flask (8790). The local live server was RESTARTED on current code later on 2026-08-23 after Ainz-sama authorized PID-specific kills (stale 8790 server + test zombies 8791/8792/8793 all `taskkill /pid`-ed after CommandLine verification; QwenPaw daemon on 8088 untouched); post-restart: smoke 36/36, probe_p1 13/13, probe_r23 6/6 on live AND public. Two small runtime logs (`pages_test.log`, `pages_test_8793.log`) slipped into f4a1387 and are now gitignored but still tracked — untrack with `git rm --cached pages_test.log pages_test_8793.log && git commit` when convenient (policy blocks rm in Mare's session). STANDING ADVISORY: rotate the exposed PAT. Rollback: `git reset --hard d608a9f`.

| R23: PAGES 404 FIX + RIBBON RE-ANCHOR — (1) `descendToMap` (landing orrery: first zoom → click world) used a bare `'/map/'` literal that 404s at the Pages domain root; now reads the Map href from `#site-nav`, prefix-correct in every environment. (2) Ribbon redesign under Ainz-sama's discretion ("change it if it continues not to work"): the silk no longer drapes over the shelf edge via runtime getBoundingClientRect margin math (the desync/drift source on slow devices); it is now a bookmark SEWN AT THE FOLIO'S TOP EDGE — constant -14px CSS tuck, identical on all viewports, nothing to measure. Visual language kept (red silk, chapter numerals, sway, waiting sliver, unfurl gated by whenTomeLanded 33–52ms after settle) | VERIFIED 2026-08-23 (probe_r23.py 6/6 on local mirror AND public Pages; probe_pages.py 11/11 public; Actions run 32666484106 = success) | commit e2c301b; revert = one commit if the old drape is preferred | 2026-08-23 |

---

## 2026-12-04 — Arc I ch1 & ch2 reforge (Draft Two supersession)

Ainz-sama's order: *"illustrations need to change for both chapter 1 and two."* Both served covers
illustrated Draft One beats that the Draft Two rewrites deleted, so both were replaced outright:

| Chapter | Was | Now | Bytes | Backend |
|---------|-----|-----|-------|---------|
| arc1-01 | `chapter-arc1-01-v3.png` — "Through the Long Dry" (pre-Mare history, never audit-reviewed) | `chapter-arc1-01-v6.png` — ragged figure entering Styxian at the east gate, four unlit rune-glass pillars, two suns low left, backlit silhouette | 2,168,377 | Qwen-Image-2.1-Turbo |
| arc1-02 | `chapter-arc1-02-v4.png` — "The Chamber", Kyre-carved bronze doors (scene deleted in Draft Two) | `chapter-arc1-02-v8.png` — the crowd beat: giant with hard-light staff, fallen guard + kneeling guard, upright Shadow Paw cub, gate arch, two suns | 2,227,196 | Qwen-Image-2.1-Turbo |

Both are **🟡 pending Ainz-sama's verdict** and both are already served (verified: the live page at
`http://127.0.0.1:8790/` references `chapter-arc1-01-v6.png` and `chapter-arc1-02-v8.png`;
both files return `200` under `/static/images/`). No code change and no `regenerate_chapters.py` run was
needed — `get_chapter_images()` takes the highest version on its own.

**Forge trail (7 strikes, all self-audited on WebP derivatives before shipping):**
arc1-01 v4 → v5 → v6 (striping on lit fur survived two explicit bans; the silhouette strategy ended it),
arc1-02 v5 → v6 → v7 → v8 (cub collapsed to a quadruped kitten, then three suns twice, then clean).
Rejected intermediates still on disk: `chapter-arc1-01-v4/v5`, `chapter-arc1-02-v5/v6/v7`.
Together with the superseded `chapter-arc1-01-v3` and `chapter-arc1-02-v4` they move to
`archive/images-of-ethra/`, annotated in its README, **once Ainz-sama locks the successors**
(2026-08-25 archive ruling — moved, never deleted).

### Backend alert (2026-09-16 ruling partially inoperative)
`Qwen-Image-2512-GGUF` is now failing **server-side**: `http=0` connection resets and `http=500` with an
empty body, including one attempt killed at **1,115 s** when driven directly with an 1,800 s client
timeout (`lemon_long.ps1`), which rules out the wrapper's 900 s `TimeoutSec`. The model is still listed in
`/v1/models` and the endpoint is healthy — `Qwen-Image-2.1-Turbo` returns in ~40 s on the same server.
`Flux-2-Klein-9B-GGUF`, the documented fast-iteration and edit fallback, **is no longer served at all**.
Consequence: the default forge model for Ethra is unavailable until the server is repaired, and the local
edit path (`-RefPath` on Flux) is gone too. v6/v8 were forged on `Qwen-Image-2.1-Turbo` under the identical
prompt and drift-ban discipline; a 2512 re-strike is available on Ainz-sama's word when the route recovers.
---

## 2026-12-08 — the morphology law + the ch5 cavern reserve (Ainz-sama)

**Ainz-sama's morphology ruling (covers ch3/ch5).** *"ajani must be a liger bigger than uthgard with sparse
mane, while uthgard must be a lion… they read as tigers an adult an a cub, they are both adults."* Codified in
the race style guide (§Wengari Morphology + Appendix A26): Uthgard IX a true maned **lion**; Ajani a **liger**
(lion sire × tigress dam, §A17/O37) **larger than Uthgard**, sparse short mane, both full-grown adults. The
drift-ban set is fixed to ban the quadruped posture and the kitten scale, never the species nouns. Morphology
reference plate: `chapter-arc1-03-v4` (the throne). Reforge: ch3 v10, ch5 v6.

**The ch5 cavern reserve.** `chapter-arc1-05.png` (the cavern flower-thing, unversioned base plate) is the
GitHub-served ch5 image Ainz-sama handed back on 2026-12-08: *"save this one > you might be able to use it for
the chapter ill provide later… we might re use it."* Reserved for future reuse; not archived, not overwritten
by the ch5 reforge.

### Reforge results (2026-12-08, the morphology law applied)
- **ch3 → v10** (`chapter-arc1-03-v10.png`, 2,118,091 B, seed 20261209): the duel with Ajani a tawny liger
  taller/broader than Uthgard (a full-maned lion). Self-audit PASS; birds 6 not 7 (count-drift), gold wash.
- **ch5 → v7** (`chapter-arc1-05-v7.png`, 2,448,154 B, seed 20261211): the embrace with Uthgard a crowned
  maned lion and Ajani a tawny liger held close. v6 (seed 20261210) REJECTED on self-audit (human-king prior);
  v7 fixed it. Both 🟡 pending Ainz-sama's verdict.