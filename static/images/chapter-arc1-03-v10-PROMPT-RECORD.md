# chapter-arc1-03 v10 Prompt Metadata

## Source
- Path: D:\.qwenpaw\workspaces\default\media\chapter-arc1-03-v10.png
- Bytes: 2,118,091
- Dims: 1024x1024 · Seed: 20261209
- Backend: local Lemonade `Qwen-Image-2.1-Turbo` (Ainz-sama's approved cover model, 2026-12-08 ruling),
  REST press `skills/lemonade-image/lemon_image.ps1`, one pass, no 500. No `-Steps`; inline negatives.

## Intended composition (the father-and-son duel, morphology-corrected)
Ainz-sama's 2026-12-08 ruling: Ajani a **liger larger than Uthgard, sparse-maned**; Uthgard a **true lion**;
both full-grown adults. The duel beat: Ajani (left, three-quarter from behind) a tawny liger with faint spine
stripes and a ringed tail, broader than his father, gripping the root-coiled green-flame spear; Uthgard IX
(right) a full-maned lion in imperial regalia, golden spear upright; the spears cross at the heart; seven fire
birds between; two suns (gold upper-left, red upper-right); sepia parchment, Vagabond ink. Morphology
reference: `chapter-arc1-03-v4` (the throne).

## Drift-bans applied (inline)
- universal set (photorealism, 3D, CGI, watercolour on skin, painted flesh, cyan, droplet, Plains-Indian,
  second limb/spear, frontal humanoid face, modern clothing, orb/sphere/burst, low quality, text/frame)
- **morphology fix (style guide A26):** ban the posture and scale, not the species — `big cat on all fours,
  quadruped, kitten, cat cub, domestic cat, cub-sized, bold tiger stripe on either figure`; the words *liger*
  and *lion* stay positive vocabulary.

## Self-audit findings (view_image on the WebP derivative, 221 KB)
- Morphology HOLDS: Ajani a tawny liger (faint stripes, ringed tail) standing taller and broader than
  Uthgard; Uthgard a full-maned lion in regalia; both adults; the crossed spears in green flame; two suns.
- Drift (non-blocking): birds number six (2 red, 1 blue, 3 white) not seven — the known qwen count-drift;
  Ajani's fur carries a gold wash rather than pure ink; Ajani's mane not legible from the back angle.

## Audit contract
- view_image self-audit on the WebP derivative; Ainz-sama audits ex post and his verdict is final.
- Status: 🟡 pending verdict; site serves v10 (highest version wins in get_chapter_images).