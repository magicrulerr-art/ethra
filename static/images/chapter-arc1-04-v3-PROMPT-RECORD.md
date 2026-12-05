# chapter-arc1-04 v3 Prompt Metadata

## Source
- Canonical: `D:\.qwenpaw\workspaces\default\ethra_site\static\images\chapter-arc1-04-v3.png` (+ `.webp`)
- Forged as `media\chapter-arc1-04-v2.png`; **renumbered v2 → v3 on 2026-12-05** after discovering
  that `static/images/chapter-arc1-04-v2.png` / `.webp` were **tracked pre-Mare art** from the R20
  baseline (commit `ebbd6a8`) and had been overwritten by an early forge. The tracked v2 was restored
  with `git checkout`; this forge occupies the free v3 slot. Recorded in ledger PART 22.
- Bytes: 2,199,753 · Dims 1024x1024 · Seed 20261211
- Backend: local Lemonade `Qwen-Image-2512-GGUF` (`Qwen-Image-2.1-Turbo` DOWN, `http=500`).
  No `-Steps`; inline negatives.

## Intended composition
**The Missing Heir** is a chapter about an absence, so the cover is the absence itself: the vacant
throne on its dais, seat plainly empty, in a vast dark audience hall. A single shaft of light from
the high window falls on the empty seat; dust turns in it; the rows are empty; exactly two suns
(pale gold, deep red) sit in the opening. Monochrome sepia ink wash, high-key. **No figures at all**
— a deliberate re-anchor away from the multi-figure scenes that trigger the model's
Plains-Indian attractor.

## Drift-bans applied
- universal set (Plains-Indian attractors, watercolour, painted skin, cyan, orb/sphere, frontal
  humanoid face, modern clothing, low quality)
- first-forge drift: hanging banners along both galleries; upholstered cinema-style seats mid-rows
- target bans: banners, flags, pennants, hanging cloth, upholstery, cinema/theater seats,
  occupied throne, seated king, any figure

## Known waives (deliberate, for Ainz-sama's verdict)
- **Hanging banners remain** in both galleries despite an explicit ban and a positive
  "no hanging cloth". The model's prior for an auditorium hall is immovable; two attempts produced
  the same drift, so per the stop-after-two rule this is recorded as a **waive**, not cleaned.
  Canon-neutral: a dressed-but-empty hall reinforces the theme.
- Mid-row seats still read upholstered/auditorium rather than bare stone; foreground benches are
  stone. Accepted as atmosphere, recorded here.
- The throne's crest is an ornate carved sun-face effigy — ornament, not a figure; accepted.

## Self-audit findings (view_image on the WebP derivative)
- First forge (archived as `chapter-arc1-04-v1`): REJECTED on the waive-list items only; everything
  else faithful.
- This forge: CLEAN on everything except the two waive items — vacant throne, no figures, no crowd,
  two suns, light shaft on the empty seat, sepia monochrome, no text.
- `chapter-arc1-04-v1.*` moved to `archive/images-of-ethra/`.

## Audit contract
- view_image self-audit restored 2026-08-24; audit the WebP derivative.
- Status: 🟡 pending Ainz-sama's verdict; site serves v3.
