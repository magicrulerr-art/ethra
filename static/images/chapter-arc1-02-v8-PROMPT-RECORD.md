# chapter-arc1-02 v8 Prompt Metadata

## Source
- Forged: 2026-12-04, local Lemonade server `http://192.168.86.152:13305`
- Model: **`Qwen-Image-2.1-Turbo`** (see "Backend deviation" in `chapter-arc1-01-v6-PROMPT-RECORD.md`)
- `-OutPath`: `media\chapter-arc1-02-v8.png` → canonical `ethra_site\static\images\chapter-arc1-02-v8.png`
- Bytes: 2,227,196 · sha-256 prefix `4b515a67da28` · dims 1024x1024 · seed 4231
- OK line: `OK via=generations file=media\chapter-arc1-02-v8.png bytes=2227196 dims=1024x1024 seed=4231`

## Intended composition
The chapter's final frame, quoted: *"…he sees the tallest Wengari he has ever seen, holding a hard-light
staff, one paw over a knocked-out guard, while another guard points his spear at him as he looks out
across the crowd. On the floor, a cowering Shadow Paw cub."*

The giant, **three-quarter from behind**, unmarked tawny fur, thick mane, tattered rags and bark-cloth
arm wraps, standing **utterly still** — stillness-after-violence rather than an active combat pose —
holding **a long straight shaft of pale radiance**, sharp-edged, no hilt. At his feet, lower left, a
**small anthropomorphic feline child standing upright on two legs** (Shadow Paw cub, black fur, large
ears, thin tail, scrap of coarse cloth), one paw raised to her mouth, looking up. Right: one armored
guard **kneeling with a spear held low**, beside the **fallen** man on the flagstones. The colossal
arched gate of Styxian at the right, drifting sand, long raking shadows, and **exactly two suns** low at
the left in the canonical arrangement. A far crowd of tiny faceless hooded silhouettes at forty percent.

## Drift-bans applied
- Universal set (Plains-Indian attractors, `watercolor wash`, `painted skin tones`, `color`, `cyan`,
  `glowing orb`, `energy ball`, `sphere burst`, `modern clothing`, `second arm`, `third arm`,
  `second paw`, `second elbow`, `twisted elbow`, `frontal humanoid face`, `readable text`, `letters`,
  `watermark`, `banner`, `low quality`, `grunge`).
- Species set, including the cub-specific set named by the arc6-01 precedent: `kitten`, `cat on four legs`,
  `quadruped cat`, `domestic cat`, `house cat`, `sitting pet`, `puppy`, `human child`, `human baby` —
  plus the positive insistence that the cub is *"the same species as the giant but tiny"* and
  *"MUST be a bipedal feline child standing on two legs"*.
- Markings set: `stripes`, `spots`, `rosettes`, `tiger`, `real lion on all fours`.
- Weapon set: `sci-fi rifle`, `laser pistol`, `lightsaber hilt`, `glowing orb`, `energy ball`.
- Action set: `mid-air tackle`, `jumping figure`, `active combat`, `blood`, `wound`.
- Sun-count set: `third sun`, `three suns`, `multiple suns`, `extra light discs`, `row of suns`.

## Known waives (deliberate)
- **No charging Stripe Paw** in frame. The chapter's last line is a spear-tall Stripe Paw pushing through
  the crowd to tackle him, but a second named figure mid-tackle is exactly the merge/fuse risk the
  2026-08-25 crowd-counting doctrine warns about. The plate holds the stillness one heartbeat *before* it.
- Crowd count is deliberately not load-bearing: tiny, back-viewed, faceless.
- Twin-suns block applied (exterior beat) in the canonical arrangement.
- No Ember block — the mount is not in this beat.

## Version history (why v8 and not v5)
| Ver | Seed | Model | Verdict at self-audit |
|-----|------|-------|------------------------|
| v5 | 4202 | Qwen-Image-2512-GGUF | REJECTED — the Shadow Paw cub collapsed into a quadruped house-kitten (documented attractor) |
| v6 | 4212 | Qwen-Image-2512-GGUF | REJECTED — cub correctly upright and clothed, but three suns in the sky |
| v7 | 4212 | Qwen-Image-2.1-Turbo | REJECTED — composition excellent, still three suns |
| **v8** | 4231 | **Qwen-Image-2.1-Turbo** | **CLEAN** — sun count fixed by restating it as a hard limit ("TWO SUNS AND NOTHING ELSE, no more than two") and banning `row of suns` |

Note on method: v6→v7 reused seed 4212 across a model change, which changed the image completely —
seed is not portable between models, so seed control is not a lever here.

## Self-audit findings (view_image on the WebP derivative)
WebP derivative: `chapter-arc1-02-v8.webp`, 277,882 B, sha prefix `4655bdd1a1ee`.
- ✅ Sepia parchment, pure black ink, high-key; no color casts beyond sepia.
- ✅ Giant: bipedal, maned, unmarked, rag kilt, bark-cloth wraps, back three-quarter with a feline
  profile — no human face, no stripes.
- ✅ Hard-light staff: a straight luminous shaft with clean edges, no hilt, no orb, no burst.
- ✅ **Cub is bipedal and clothed**, small, black, large-eared, one paw to her mouth, looking up — the
  species error is corrected.
- ✅ Kneeling armored guard holding a spear low, and the fallen guard on the flagstones beside him.
- ✅ **Exactly two suns**, larger high-left, smaller below-right — canonical arrangement restored.
- ✅ Colossal arched gate at the right, drifting sand, long shadows, tiny faceless crowd at the street edges.
- ✅ No readable text, no banners, no blood, no mid-air action.
- ⚠️ Guard armour reads European-medieval rather than Wengari-Latin; consistent with previously locked
  covers in this register, so not treated as drift.
- ⚠️ The cub's face is cuter and larger-eared than a warrior-child; still clearly an upright feline child,
  and the alternative (a more adult face at cub scale) previously drifted to human. Accepted.
- ⚠️ The giant faces right rather than straight down the street; composition reads as "he has turned
  toward the roar", which matches Malakai's angle on the scene. Accepted.

## Audit contract
- `view_image` self-audit performed on the WebP derivative before shipping (master PNG exceeds the
  2 MB vision-transport limit), per the 2026-08-24 ruling.
- Ainz-sama audits ex post and his verdict is final. Status is 🟡 pending until he speaks.
