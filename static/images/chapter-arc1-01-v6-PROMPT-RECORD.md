# chapter-arc1-01 v6 Prompt Metadata

## Source
- Forged: 2026-12-04, local Lemonade server `http://192.168.86.152:13305`
- Model: **`Qwen-Image-2.1-Turbo`** (see "Backend deviation" below)
- `-OutPath`: `media\chapter-arc1-01-v6.png` → canonical `ethra_site\static\images\chapter-arc1-01-v6.png`
- Bytes: 2,168,377 · sha-256 prefix `11ea9456ba6e` · dims 1024x1024 · seed 4221
- OK line: `OK via=generations file=media\chapter-arc1-01-v6.png bytes=2168377 dims=1024x1024 seed=4221`

## Intended composition
The chapter's own closing image: *"At the east gate, a spear-and-a-half figure dressed in brown rags
is entering the city."* One enormous anthropomorphic feline humanoid, seen **from directly behind as a
dark backlit ink silhouette** — outline of a thick mane, one feline ear, a long tail, the ragged hem of
brown cloth catching pale light — standing alone in a colossal sigil-carved stone gate of a desert
capital. Beyond him, up a processional street, **four tall unlit rune-glass pillars** in a receding row,
tower-scale. **Exactly two suns** low at the left (larger disc + smaller disc slightly right and below),
drifting sand, long raking shadows, tiny faceless hooded silhouettes at forty-percent strength.
Mood: a dead man returning home on the day his father must name an heir.

## Drift-bans applied
- Universal set: Plains-Indian attractors (apache / cherokee / plains indian / war bonnet / feathered
  headdress / plaid blanket / native american / totem / dreamcatcher), `watercolor wash`,
  `painted skin tones`, `painted flesh`, `color`, `cyan`, `bright blue`, `glowing orb`, `light sphere`,
  `sphere burst`, `droplet fountain`, `falling liquid`, `modern clothing`, `manufactured accessories`,
  `second elbow`, `twisted elbow`, `rotated shoulder`, `second arm`, `third arm`, `second paw`,
  `second hand`, `frontal humanoid face`, `readable text`, `letters`, `watermark`, `signature`,
  `banner`, `low quality`, `grunge`.
- Species set: `human face`, `human skin`, `human figure`, `real lion`, `quadruped`, `kitten`, `domestic cat`.
- **Markings set (the reason v6 exists): `stripes`, `spots`, `rosettes`, `tiger markings`, `fur pattern`.**
- Sun-count set: `third sun`, `three suns`, `extra suns`, plus the positive instruction
  "no other light discs in the sky".

## Known waives (deliberate)
- **Twin-suns block IS applied** (this is an exterior dawn beat), in the canonical arrangement
  per `MEMORY.md`: larger pale disc at the left, smaller disc right-and-below.
- No Ember block — the mount is not in this beat.
- No clothing-fix delta needed: the rag-cloth description held from v4 onward, so the
  `nude / bare-chested / loincloth` ban set was not required.
- Face deliberately suppressed (silhouette) rather than modeled — see version history.

## Version history (why v6 and not v4)
| Ver | Seed | Model | Verdict at self-audit |
|-----|------|-------|------------------------|
| v4 | 4201 | Qwen-Image-2512-GGUF | REJECTED — faint tiger-striping on haunch and tail; Bright Paws are unmarked |
| v5 | 4211 | Qwen-Image-2512-GGUF | REJECTED — striping worse (rings on tail, bands on shoulder) despite explicit ban; pillar caps drifted to domes |
| **v6** | 4221 | **Qwen-Image-2.1-Turbo** | **CLEAN** — silhouette strategy removed the fur surface the stripes were painting on |

Strategy per Step 3 hierarchy: *strip down, don't add*. Two explicit stripe bans in a row failed on a
lit, detailed body, so the third strike removed the lit fur altogether — the proven
from-behind-silhouette composition from the 2026-06-16 lesson set.

## Backend deviation (recorded honestly)
The standing ruling (2026-09-16) names `Qwen-Image-2512-GGUF` as the forge default. During this session
that model began failing **server-side**: `http=0` (connection reset) and `http=500` with an empty body,
including one attempt that died after **1,115 s** — driven directly at the endpoint with a 1,800 s client
timeout via `lemon_long.ps1`, so this is not the wrapper's 900 s `TimeoutSec`. `/v1/models` still lists it
and the route itself is healthy (`Qwen-Image-2.1-Turbo` returns in ~40 s on the same endpoint).
`Flux-2-Klein-9B-GGUF` is **no longer served**, so the documented fast-iteration fallback is gone.
v6 and chapter 2's v8 were therefore forged on `Qwen-Image-2.1-Turbo`, the same Qwen-Image family,
local, under the identical prompt and drift-ban discipline. A 2512 re-strike is available on Ainz-sama's
word once the route recovers; the silhouette composition should transfer to it unchanged.

## Self-audit findings (view_image on the WebP derivative)
WebP derivative: `chapter-arc1-01-v6.webp`, 278,648 B, sha prefix `5cf961fddc72`.
- ✅ Sepia parchment + pure black ink cross-hatching, high-key, Vagabond register.
- ✅ Bipedal feline silhouette from behind; mane, ears and long tail all legible; no facial features.
- ✅ **No stripes, spots or rosettes anywhere** — the marking drift is gone.
- ✅ Colossal carved gate with angular sigil bands (no readable lettering).
- ✅ Row of tall monolithic pillars beyond, unlit, receding into haze.
- ✅ Exactly two suns, low left, larger above / smaller below-right — canonical arrangement.
- ✅ Tiny faceless hooded figures at low strength; no foreground crowd; no humans.
- ✅ Drifting sand and a long raking shadow anchoring the figure to the ground.
- ⚠️ Soft point for Ainz-sama's eye: the pillars read as a receding **row** rather than an unmistakable
  count of four (the two near piers read as the gate's own jambs). The count is not load-bearing in the
  chapter text at this beat, but if he wants exactly four unmistakable pillars, v7 should name
  "four and only four pillars beyond the gate" and suppress the near piers.
- ⚠️ Silhouette reads slightly lupine at the ear tips; mane mass keeps it feline. Accepted:
  a backlit silhouette cannot resolve ear shape, and a modeled face is what drifted before.

## Audit contract
- `view_image` self-audit performed on the WebP derivative (master PNG exceeds the 2 MB vision-transport
  limit) before shipping, per the 2026-08-24 ruling.
- Ainz-sama audits ex post and his verdict is final. Status is 🟡 pending until he speaks.
