

---

# PART 34 — Chapter 6 complete dictation received, sealed, and mended (2026-12-06)

**Intake.** Ainz-sama: *"The chapter arrived incomplete, this is the complete file >>"* followed by the
full text of ch6. Sealed verbatim, before any other action, to
`rewrite/source/chapter-arc1-06-ainz-dictation-2026-12-06-complete.md` — **6,492 B**, sha
**`4e977c5642c4acf76c101aab80b1945bca60469435139299dd6ff50be6d23734`**, 1,249 words, 58 lines.

**Diff of the two seals (`difflib`, not by eye).** The 2026-12-04 fragment (`bf181ff64190`, 3,754 B)
lands inside the complete text **byte-identical**. Exactly three deltas: the old header line
`"the families move">` is gone; Chandra's closing line gains *"By the time chandra finishes speaking raja
is already gone"*; and **three new scenes** — the arena (Vasha/Solen), the waking and the meal
(rune-glass vial, Kira, attendants, the shared meal), and Sylva's closing thought. The chapter now
**ends on Sylva's thought**, so PART 27's "ends on Chandra's cull threat" is **superseded**.

**Mend.** `rewrite/chapter-arc1-06-the-families-move-mended-2026-12-06.md` — **23,179 B**, sha
**`217866d5f840`**. Gates: **30 `<div>` opens / 30 closes** (28 dialogue-block + 2 thought-block, 28
speech-line), **0 residuals** on the full residual list, and a **verbatim diff** of mend-vs-seal whose
only non-cosmetic deltas are the **itemised** ones: **F1–F34** for the new scenes plus **7 carried
spans** from PART 26/27 which are **re-listed in the file** rather than folded in silently (the `it`
and `that` insertions, the dropped second `she`, `on→at the northern garrison`, `And→An`, `is peak→its
peak`, `with did→Why did`). Mare's own one-word substitution — *"then speaks"* → *"and speaks"* — was
caught by the gate and **reverted**; the file records the correction.

**Supersession (archive-not-delete).** PART 26's mend is **kept**, banner added:
`chapter-arc1-06-the-families-move-mended-2026-12-05.md` now **9,203 B**, sha **`c814d639ca0b`** (sha
moved from `97a4517b2168` **because of the banner**, not the body). **The PART 26 mend's body is a
verified byte-exact prefix** of the new mend's body (5,039 B of shared text, `startswith` → True):
scenes 1–4 did not move one letter.

**Canon measurements behind the mend (all read off disk).**
- **`a full tour is five` is locked guide canon, not new**: `ethra_races_style_guide.md:185` *"a standard
  tour is just five years"*; `:121` *"the emperor must serve the full military tour or he won't be
  respected"*; `chapter-arc1-03.md:89` already used *tour* undefined. This chapter puts the guide's
  number onto the page.
- **`He served only two years` is Vasha's own figure from ch1** — `chapter-arc1-01.md:110` *"the whole
  two years he was there… by coin, I will make him general"*. Her scene is the cash-out.
- **`only I can grant him release` sits on the guide's power map** — `:121` *"the true power resides on
  the twelve generals of the legion"*; Vasha is one of the twelve (`:2528` Stripe Paw general, 2.0 m).
- **The meal is ch2's street served indoors** — `chapter-arc1-02.md:52` *"Charred vegetables!!"*, `:67`
  *"charred sweet vegetables — his favorite dish"*, `:44` *"Warm melon juice"*.
- **The grumble device is his, and it is promoted** — `chapter-arc1-02.md:10` and `:67` give it twice to
  him alone; here his grumbles, **then hers**.
- **`giant brute` is Kira's word from ch2** — `chapter-arc1-02.md:90`.
- **Sylva's closing thought is a bookend to `chapter-arc1-01.md:48`** — *"How could my predictions have
  been so wrong?… I am the prodigy of my generation."* Arc I's first doubt is answered in the same
  vocabulary by the same Wengari.
- **Term form settled**: `rune-glass` 108 : `runeglass` 0 → mended to the corpus form.
- **Collision logged**: here/ch1 Solen is Vasha's legion adjutant; in Draft One (`arc3-03:36`,
  `arc4-01:37/210`) **Solen is the Bright Paw High Priest** → **D4**.

**Open asks from this dictation — D1–D10, plus carried C3 and C5.** Headline items: **D1** the rite he
demanding proof of when Kareth says he *failed the trial* and the guide admits only trial-passed youth
to the legions; **D2** statute or Vasha's swagger (guide says *respected*, Vasha says *by law*);
**D3** whether *"No Collegium, no legion tours"* (`source/arc1-sketch-2026-12-02.md:27`) is void under
the 2026-12-03 supersession ruling; **D4** the two Solens; **D5** Vasha's golden hue vs her fixed Stripe
Paw canon; **D6** the sun-peak clock with six scenes and a meal passing; **D7** what *"at the same
time"* is simultaneous with; **D8** whether to name the Steadfast; **D9** the Motted Paw blow that no
published chapter shows Sylva landing; **D10** whether Vasha's release power is absolute. **C3** (the
Kareth spar anchor) and **C5** (whose daughter) remain unanswered, so the mend stays **HELD** — no
publish word was given, and none of `chapters/` was touched this turn.
