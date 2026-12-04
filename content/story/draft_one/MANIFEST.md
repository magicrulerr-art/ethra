# Draft One — frozen baseline (manifest)

Generated 2026-11-30 by Mare Bello Fiore from `content/story/chapters/`. **These files are the
record of what was published, and are immutable**: never edit a file in this folder.
Draft Two chapters are authored fresh and published into `content/story/chapters/`.

Why the archive sits here: `server.py:459` globs `content/story/chapters/chapter-arc*.md`
non-recursively, so `content/story/draft_one/` is invisible to the site — nothing about
the live pages changes because of this folder.

## What is frozen here

| Part | Where | Why it is part of the baseline |
|---|---|---|
| The 54 served splits | `draft_one/chapter-arcN-MM.md` | Exactly what readers saw |
| The clean umbrella masters | `draft_one/masters/chapter-NN.md` | The authored source the splits are generated from |
| Arc landing pages | `draft_one/arcs/arc-NN.md` | Theme statements per arc |
| Split manifest | `draft_one/arcs.json` | Titles, sub_titles, split_anchors — without it Draft One cannot be rebuilt |

_Note: the raw dictation ledgers in `content/story/raw/` are the original scene input and
stay in place — they are the quarry the rewrite draws stone from, not part of the frozen draft._

## Baseline totals

| Measure | Value |
|---|---|
| Chapters | 54 |
| Words | 248,266 |
| unbalanced HTML (total occurrences) | 0 |
| mojibake (total occurrences) | 0 |
| game-mechanic leak (total occurrences) | 12 |
| modern idiom (total occurrences) | 6 |
| AI tic (total occurrences) | 11 |
| authorial leak (total occurrences) | 11 |

## Per-chapter ledger

| File | Arc | Ch | Words | sha256/10 | unbalanced HTML | mojibake | game-mechanic leak | modern idiom | AI tic | authorial leak |
|---|---|---|---|---|---|---|---|---|---|---|
| `chapter-arc1-01.md` | 1 | 01 | 1,635 | `7cfe9fb731` | 0 | 0 | 0 | 0 | 2 | 0 |
| `chapter-arc1-02.md` | 1 | 02 | 1,591 | `ea9160d5e7` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc1-03.md` | 1 | 03 | 1,662 | `471b4e8625` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc1-04.md` | 1 | 04 | 1,630 | `81048babf6` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc1-05.md` | 1 | 05 | 1,550 | `7626dc751b` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc1-06.md` | 1 | 06 | 1,034 | `f49cec7572` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc2-01.md` | 2 | 01 | 3,672 | `03872f0261` | 0 | 0 | 0 | 0 | 1 | 2 |
| `chapter-arc2-02.md` | 2 | 02 | 3,749 | `bf47b180c1` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc2-03.md` | 2 | 03 | 3,595 | `aa10c1e949` | 0 | 0 | 0 | 1 | 0 | 0 |
| `chapter-arc2-04.md` | 2 | 04 | 3,643 | `3d80965840` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc2-05.md` | 2 | 05 | 3,688 | `89971e464c` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc2-06.md` | 2 | 06 | 3,670 | `0d9414fe9e` | 0 | 0 | 0 | 0 | 0 | 2 |
| `chapter-arc3-01.md` | 3 | 01 | 7,420 | `65120580ee` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc3-02.md` | 3 | 02 | 7,602 | `5a71fa31a3` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc3-03.md` | 3 | 03 | 7,671 | `9dcfcdf604` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc3-04.md` | 3 | 04 | 7,563 | `78bb16c5f6` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc3-05.md` | 3 | 05 | 7,817 | `a6ed6eb84b` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc4-01.md` | 4 | 01 | 9,660 | `79aa8ab623` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc4-02.md` | 4 | 02 | 9,742 | `b44eda7309` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc4-03.md` | 4 | 03 | 10,170 | `11c1e2324a` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc4-04.md` | 4 | 04 | 9,929 | `1a422f3412` | 0 | 0 | 0 | 1 | 0 | 0 |
| `chapter-arc4-05.md` | 4 | 05 | 9,943 | `16361ae3a1` | 0 | 0 | 0 | 0 | 0 | 2 |
| `chapter-arc4-06.md` | 4 | 06 | 9,855 | `075c09f2e5` | 0 | 0 | 0 | 0 | 0 | 1 |
| `chapter-arc5-01.md` | 5 | 01 | 4,632 | `7d5828e606` | 0 | 0 | 2 | 0 | 0 | 0 |
| `chapter-arc5-02.md` | 5 | 02 | 2,472 | `358f2656ca` | 0 | 0 | 1 | 0 | 0 | 0 |
| `chapter-arc5-03.md` | 5 | 03 | 3,259 | `d663c554e7` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-04.md` | 5 | 04 | 861 | `0a10a14871` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-05.md` | 5 | 05 | 578 | `4ffb68a0e1` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-06.md` | 5 | 06 | 3,548 | `7b11729706` | 0 | 0 | 7 | 0 | 0 | 0 |
| `chapter-arc5-07.md` | 5 | 07 | 2,014 | `c0796a06db` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-08.md` | 5 | 08 | 524 | `e34d4e46c4` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-09.md` | 5 | 09 | 878 | `e8ce63f976` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc5-10.md` | 5 | 10 | 2,822 | `fb5484df5e` | 0 | 0 | 0 | 0 | 0 | 1 |
| `chapter-arc5-11.md` | 5 | 11 | 5,755 | `9ce0b71695` | 0 | 0 | 0 | 0 | 0 | 1 |
| `chapter-arc5-12.md` | 5 | 12 | 981 | `da1a834d2e` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-13.md` | 5 | 13 | 647 | `13c56e735a` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-14.md` | 5 | 14 | 726 | `ac04dff9ba` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-15.md` | 5 | 15 | 535 | `605e626d90` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-16.md` | 5 | 16 | 1,205 | `7af292daff` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-17.md` | 5 | 17 | 863 | `ed8ca7d94e` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-18.md` | 5 | 18 | 2,749 | `cba31e6e8c` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-19.md` | 5 | 19 | 1,603 | `64cd39cf23` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-20.md` | 5 | 20 | 620 | `999b94be1b` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-21.md` | 5 | 21 | 814 | `720d7cd72b` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc5-22.md` | 5 | 22 | 1,546 | `1e094a9605` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc6-01.md` | 6 | 01 | 13,578 | `eaad4e2a15` | 0 | 0 | 0 | 2 | 0 | 0 |
| `chapter-arc6-02.md` | 6 | 02 | 13,359 | `0d4c160616` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc6-03.md` | 6 | 03 | 13,072 | `ceaa6d4c18` | 0 | 0 | 0 | 1 | 0 | 1 |
| `chapter-arc6-04.md` | 6 | 04 | 12,907 | `0bde02d8ca` | 0 | 0 | 2 | 0 | 0 | 1 |
| `chapter-arc6-05.md` | 6 | 05 | 13,249 | `c8e0f3948b` | 0 | 0 | 0 | 1 | 1 | 0 |
| `chapter-arc7-01.md` | 7 | 01 | 7,887 | `71703c5f54` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc7-02.md` | 7 | 02 | 3,039 | `f7a3b16be8` | 0 | 0 | 0 | 0 | 1 | 0 |
| `chapter-arc7-03.md` | 7 | 03 | 2,546 | `1d21003591` | 0 | 0 | 0 | 0 | 0 | 0 |
| `chapter-arc7-04.md` | 7 | 04 | 506 | `4a78b972c8` | 0 | 0 | 0 | 0 | 0 | 0 |

## Leak ranking — worst ten by density (rewrite priority signal)

Ranked per 1,000 words, because a 13,000-word chapter will always out-flag a 600-word one.

| Rank | File | Words | Total flags | Per 1k | Breakdown |
|---|---|---|---|---|---|
| 1 | `chapter-arc5-06.md` | 3,548 | 7 | 2.0 | game-mechanic leak 7 |
| 2 | `chapter-arc1-01.md` | 1,635 | 2 | 1.2 | AI tic 2 |
| 3 | `chapter-arc5-09.md` | 878 | 1 | 1.1 | AI tic 1 |
| 4 | `chapter-arc2-01.md` | 3,672 | 3 | 0.8 | AI tic 1, authorial leak 2 |
| 5 | `chapter-arc1-04.md` | 1,630 | 1 | 0.6 | AI tic 1 |
| 6 | `chapter-arc2-06.md` | 3,670 | 2 | 0.5 | authorial leak 2 |
| 7 | `chapter-arc5-01.md` | 4,632 | 2 | 0.4 | game-mechanic leak 2 |
| 8 | `chapter-arc5-02.md` | 2,472 | 1 | 0.4 | game-mechanic leak 1 |
| 9 | `chapter-arc5-10.md` | 2,822 | 1 | 0.4 | authorial leak 1 |
| 10 | `chapter-arc7-02.md` | 3,039 | 1 | 0.3 | AI tic 1 |

## Fragments under 1,000 words (scene-level leftovers, not chapters)

`chapter-arc5-04.md` (861 w), `chapter-arc5-05.md` (578 w), `chapter-arc5-08.md` (524 w), `chapter-arc5-09.md` (878 w), `chapter-arc5-12.md` (981 w), `chapter-arc5-13.md` (647 w), `chapter-arc5-14.md` (726 w), `chapter-arc5-15.md` (535 w), `chapter-arc5-17.md` (863 w), `chapter-arc5-20.md` (620 w), `chapter-arc5-21.md` (814 w), `chapter-arc7-04.md` (506 w)

_Regenerate with `_freeze_draft_one.py` (project root). Re-running overwrites this manifest and re-copies; it never deletes._

## Race coverage — which chapters each binding guide governs

Six of seven guides are pending with Ainz-sama. This is the reach of each guide across
Draft One, so an adherence pass can start the day a guide arrives.

| Race | Chapters mentioning it | Total mentions |
|---|---|---|
| Wengari | 49 | 663 |
| Bright Paws | 42 | 317 |
| Shadow Paws | 33 | 312 |
| Stripe Paws | 34 | 352 |
| Motted Paws | 28 | 240 |
| Snow Paws | 10 | 94 |
| Veylar | 23 | 128 |
| Pyrinae | 36 | 329 |
| Humman | 44 | 372 |
| Dragari | 10 | 37 |
| Threx | 16 | 60 |
| Chi'Thak | 11 | 16 |

### Which chapters, per race (compact — the worklist for each adherence pass)

- **Wengari** — arc1: 01(6),02(7),04(6),05(4),06(4); arc2: 01(13),02(16),03(15),04(17),05(9),06(12); arc3: 01(17),02(31),03(34),04(21),05(20); arc4: 01(31),02(19),03(31),04(11),05(10),06(20); arc5: 01(13),02(9),03(10),04(2),05(3),06(11),07(6),08(3),09(6),10(6),11(27),12(3),13(1),14(1),16(2),17(4),18(3),19(6),22(3); arc6: 01(26),02(35),03(32),04(27),05(53); arc7: 01(11),02(2),03(4)
- **Bright Paws** — arc1: 01(8),02(5),03(7),04(2),05(4); arc2: 01(14),02(7),03(8),04(3),05(2); arc3: 01(13),02(16),03(37),04(11),05(8); arc4: 01(39),02(13),03(11),04(13),05(10),06(12); arc5: 01(6),02(4),03(4),05(3),06(4),07(1),09(1),11(6),14(1),16(6),17(3),18(1),19(2),22(1); arc6: 01(4),02(6),03(2),04(8),05(6); arc7: 01(3),03(2)
- **Shadow Paws** — arc1: 01(2); arc2: 01(10),02(13),03(3),04(1); arc3: 01(5),02(14),03(31),04(25),05(13); arc4: 01(40),02(15),03(9),04(23),05(32),06(11); arc5: 01(4),02(3),03(2),06(1),07(1),10(2),11(5),12(3),17(1),19(1),22(1); arc6: 01(10),02(7),03(2),04(12),05(8); arc7: 03(2)
- **Stripe Paws** — arc1: 01(2),03(3),05(2); arc2: 01(14),02(7),03(9),04(2),05(1); arc3: 01(44),02(18),03(37),04(18),05(15); arc4: 01(38),02(22),03(10),04(7),05(24),06(13); arc5: 01(6),02(4),03(1),06(2),07(1),11(8),17(1),19(1),22(1); arc6: 01(7),02(5),03(9),04(9),05(8); arc7: 03(3)
- **Motted Paws** — arc2: 01(7),02(6),03(1); arc3: 01(6),02(6),03(24),04(33),05(24); arc4: 01(36),02(11),03(12),04(9),05(19),06(11); arc5: 01(6),02(2),03(1),06(1),07(3),10(1),11(3),18(1); arc6: 01(2),02(3),03(1),04(8),05(2); arc7: 01(1)
- **Snow Paws** — arc5: 11(4),18(2); arc6: 01(11),02(4),03(4),04(23),05(28); arc7: 01(13),02(3),03(2)
- **Veylar** — arc1: 04(1); arc2: 04(3),05(2),06(28); arc3: 01(3),02(11),03(12),04(1); arc4: 01(5),02(2),03(3),04(5),06(1); arc5: 07(1),19(1),20(1),22(1); arc6: 02(2),03(26),04(6),05(11); arc7: 01(1),03(1)
- **Pyrinae** — arc1: 01(2),02(1),05(2),06(2); arc2: 01(5),02(1),03(3),04(15),05(8),06(3); arc3: 01(28),02(13),03(23),04(12),05(10); arc4: 01(12),02(17),03(19),04(14),05(21),06(14); arc5: 02(6),03(5),05(3),06(2),07(2),09(1),10(2),14(1),18(4); arc6: 01(13),02(11),03(12),04(7),05(33); arc7: 01(2)
- **Humman** — arc1: 01(1),05(1); arc2: 01(3),02(1),03(10),04(6),05(2),06(2); arc3: 01(8),02(4),03(11),04(9),05(1); arc4: 01(5),02(16),03(6),04(15),05(26),06(27); arc5: 01(12),02(5),03(4),04(3),05(1),06(17),07(5),08(2),09(2),10(5),11(21),12(3),13(6),14(2),15(1),18(3),19(3),22(1); arc6: 01(32),02(37),03(21),04(10),05(18); arc7: 01(3),03(1)
- **Dragari** — arc1: 02(1); arc2: 03(1); arc3: 02(2); arc4: 06(7); arc5: 11(3),18(2); arc6: 01(10),02(8),04(2),05(1)
- **Threx** — arc1: 02(1),05(1); arc2: 03(7),04(3),06(1); arc3: 01(3),02(3),03(1); arc4: 01(1),02(1),03(1); arc5: 07(1); arc6: 02(2),03(24),04(2),05(8)
- **Chi'Thak** — arc1: 02(1); arc2: 01(1),02(1),03(2),06(2); arc3: 01(1),03(1),04(1); arc4: 01(4); arc6: 02(1),04(1)

### Chapters with no race mention at all (place, creature, or Deep scenes)

`chapter-arc5-21.md`, `chapter-arc7-04.md`
