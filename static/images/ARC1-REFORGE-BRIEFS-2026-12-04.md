# Cover refoge briefs — Arc I ch1 & ch2 (2026-12-04, Draft Two)

Ainz-sama's order: "illustrations need to change for both chapter 1 and two".
Both served covers are Draft One artefacts and illustrate scenes that no longer exist:
`chapter-arc1-01-v3` is ledgered as **"Through the Long Dry"** (pre-Mare history, 🟡), and
`chapter-arc1-02-v4` illustrates **"The Chamber"** — a chamber scene with the Kyre-carved bronze doors
that Draft Two deleted. Both must be replaced.

Backend: local Lemonade `Qwen-Image-2512-GGUF` (100% local ruling, 2026-09-16). No `-Steps`.
Inline negatives. 150 s cooldown between Qwen calls.

---

## B1 — `chapter-arc1-01-v4.png` · "The Prodigal Son"

**Chosen beat (canon-anchored, chapter's own closing image, quoted from the served file):**
*"At the east gate, a spear-and-a-half figure dressed in brown rags is entering the city, and thinks…"*
paired with the chapter's opening pressure: Uthgard IX, an ageing Sun whose left paw is
*"almost useless"* and who *"couldn't let it show — weakness was a sin"*, and the **four rune-glass
pillars** that an emperor must light each year at the Ludus entrance ceremony or fail in public
(*"the first time in the history of the Empire that an emperor goes to the arena and fails"*).

**Composition (one figure + architecture, per the 2026-06-16 lesson set):** a single enormous
anthropomorphic feline humanoid, **three-quarter back view, no face**, clad in tattered brown rags,
passing alone through a colossal stone gate of a desert capital at low sun. Beyond him, up a processional
street, **four tall unlit rune-glass pillars** in a row, tower-scale. Drifting sand-dust, long raking
shadows, tiny 40 %-strength anonymous silhouettes far in the background, no faces.
Twin suns per canon: larger pale disc low at the **left**, smaller disc a little **right and below**.
Mood: a dead boy walking back into a city that buried him, on the day his father must name an heir.
Why not the council scene: five named figures (Uthgard, Kareth, Nefere, Sylva) = the multi-figure
big-cat-drift trap the 2026-06-16 Ch3 iterations proved fatal, and faces betray species.

**Drift-bans:** universal set (Plains-Indian attractors, watercolour, painted skin, cyan, orb/sphere/burst,
frontal humanoid face, modern clothing, second elbow/arm/paw, low quality) + species bans
(real lion, tiger, big cat on all fours, kitten, domestic cat, human, human face, human skin) +
scene bans (no readable text or lettering on the pillars — carved sigil bands only, no banner,
no crowd in the foreground, no horse).

---

## B2 — `chapter-arc1-02-v5.png` · "Reunion at the Gates"

**Chosen beat (the chapter's own last frame, quoted):** *"…he sees the tallest Wengari he has ever seen,
holding a hard-light staff, one paw over a knocked-out guard, while another guard points his spear at him
as he looks out across the crowd. On the floor, a cowering Shadow Paw cub."*

**Composition (stillness-after-violence, per the Arc III Ch3 v3 lesson — never an active combat pose):**
the giant, **three-quarter back view, no face**, tattered brown rags, standing over the stones with a
**long shaft of pale hard light** held in one raised paw — a straight luminous rod with sharp edges,
never an orb or burst. At his feet, small and lower-left, **one slender black-furred Shadow Paw cub**
(bipedal feline child, large ears, thin tail) seated on the flagstones looking up, one paw to her mouth.
Beside them **one collapsed guard** and **one kneeling guard with lowered spear**, both simplified dark
silhouettes. The arched gate of Styxian fills the upper frame; the crowd is **tiny, distant, back-viewed
silhouettes at 40 % strength**, no faces, crowd count not load-bearing (2026-08-25 doctrine).
**No Stripe Paw charging** in this frame — a second named figure mid-tackle is the merge risk; the cliffhanger
is the *stillness before* it.
Mood: the instant a crowd understands that a buried legend is standing in their street.

**Drift-bans:** universal set + species bans (as B1, and for the cub: `kitten, cat cub, sleeping cat,
domestic cat, puppy, human child, human baby`) + weapon bans (`sci-fi rifle, laser pistol, glowing orb,
lightsaber hilt only, energy ball`) + action bans (`mid-air tackle, jumping figure, blood, wound,
evisceration`) + no readable text, no banners, no horse.

---

## Version numbers and what happens next

- Ch1: served art is **v3** → forge **v4**. Ch2: served art is **v4** → forge **v5**.
  `get_chapter_images()` prefers the highest version, so both appear on the site the moment the files land,
  no code change and **no `regenerate_chapters.py`** (barred for Arc I).
- Both new versions are shipped as **🟡 pending Ainz-sama's verdict** in `CANONICAL_VERSIONS.md`.
- The superseded `chapter-arc1-01-v3.*` and `chapter-arc1-02-v4.*` stay in place **until** he locks the
  successors — then they move to `archive/images-of-ethra/` and are annotated there (2026-08-25 ruling).
  They are not deleted.
