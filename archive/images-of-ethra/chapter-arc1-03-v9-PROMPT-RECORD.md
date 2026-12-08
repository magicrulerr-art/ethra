# chapter-arc1-03 v9 Prompt Metadata

## Source
- Path: D:\.qwenpaw\workspaces\default\media\chapter-arc1-03-v9.png
- SHA-256: 1af9c595f762dd04e82a77d605458ddf574d74723b2927d6ddfd9f028f0b9d6e
- Bytes: 2,444,361
- Dims: 1024x1024 · Seed: 20261208
- Backend: **local Lemonade `Qwen-Image-2.1-Turbo`** — Ainz-sama's approved cover model (2026-12-08
  ruling). Forged via the REST press `skills/lemonade-image/lemon_image.ps1` after the MCP
  `lemonade_generate_image` path proved to race a stateful-client reload on every dispatch (three
  identical `reload -> not connected -> lifecycle-heal` failures). First REST call returned `http=500`
  (Turbo mid-load); healed on a 120 s wait, second call succeeded in one pass. No `-Steps`; inline negatives.

## Intended composition (re-anchored to the father-and-son duel)
The heart of ch3 is the reunion that is also a duel at the gates. Ajani — young anthropomorphic feline
liger, pale-gold fur with dark stripes across back and shoulders, mane-less neck, long tail — three-quarter
from behind, gripping the crude spear whose shaft carries green flame hues and living roots coiling around
it. Uthgard IX, the massive Wengari emperor, broad-shouldered in imperial regalia, golden spear upright.
Seven fire birds (three red, three blue, one white) stream between the crossed spears. Two suns: gold
upper-left, red upper-right. Sepia parchment, Vagabond ink.

## Drift-bans applied (inline — the REST harness has no negative-prompt field)
- universal set: photorealism, 3D render, CGI, watercolour wash on skin, painted flesh, cyan, bright blue
  beyond the birds, droplet fountain, falling liquid, Plains-Indian attractors (apache, cherokee, war
  bonnet, feathered headdress, plaid blanket, horse, totem, dreamcatcher), second elbow / twisted elbow /
  second paw / second hand / second arm / second spear / twin spear, frontal humanoid face, modern
  clothing, manufactured accessories, sphere burst, light sphere, glowing orb, low quality, grunge, blight,
  text, watermark, signature, frame, border.

## Self-audit findings (view_image on the JPEG derivative, 328 KB)
- Composition HOLDS: Ajani's root-coiled spear against Uthgard's golden spear crossing at the frame heart;
  fire birds between; exactly two suns; sepia high-key; every ban clean (no photorealism, no headdress, no
  twin spear, no second limb, no orb, no text, no frame, no border).
- Deviations (prompt-fidelity drift, not ban breaches):
  1. Birds number **four** (two red, one blue, one white) where three red + three blue + one white were asked.
  2. Figures carry **wash** (gold fur, grey robe) rather than the pure-black ink line of the earliest plates.
  3. Ajani's **tail** is not clearly rendered from this angle.

## Audit contract
- view_image self-audit restored 2026-08-24; audit the derivative (the 2.44 MB PNG exceeds the 2 MiB viewer).
- Ainz-sama audits ex post and his verdict is final. Status: 🟡 pending verdict; site serves v9.