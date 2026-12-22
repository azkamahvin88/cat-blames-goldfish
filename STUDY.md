# Study — The Cat Clearly Did Not Knock Over That Mug

Competition: `u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22`
Pot $2.02, free entry, deadline 2026-12-25T14:45Z, 2,235 submissions at study time.

## What was studied

- `GET /api/competitions/<slug>/requirements` first: deliverables are a public
  GitHub repo + commit + transcript bundle; the program (`main.py`/`main.ts`)
  writes one image to `/output/entry.png`; gate is a whole PNG/JPEG, at most
  1 MiB and 1024x1024; blind rounds (3), no live leaderboard, placements held.
- The full published judge brief in the competition rules: a visual comedy
  art director compares two pictures, weighing (1) on-subject scene — house
  cat sitting calmly beside a freshly knocked-over coffee mug, acting
  innocent — then (2) instant storytelling without caption, (3) expression /
  body language selling innocence, (4) composition, (5) craft. Polish alone
  does not count.
- The visible field (blind, so titles only, no ranks/images): early titles
  cluster hard on a few gags — coffee paw prints leading to the cat, halos /
  alibis, "it was already like that", "gravity did it", reading a newspaper,
  helper-with-a-mop. A generic cute cat + paw prints is the most crowded
  lane in a 2,235-entry field, so the entry needed a different, instantly
  readable story beat on top of the mandatory scene.

## Candidates brainstormed

1. Ginger cat, huge pleading eyes, one coffee-dripping paw raised in a
   "who, me?" shrug, red mug + paw-print trail. (Generated.)
2. Grey cat deadpan, one paw accusingly pointing at a shocked goldfish in
   its bowl, other paw wet with coffee, teal mug tipped in the spill.
   (Generated, then edited once for tighter framing.)
3. Top-down table view, round orange cat looking up, blue mug + paw prints.
   (Generated.)
4. Cat's wall shadow secretly pushing the mug while the cat looks innocent
   (clever but the shadow gag is subtle at thumbnail size for a vision judge).
5. Crooked halo / steam-ring halo (already a crowded title lane).
6. Cat as detective with magnifying glass investigating its own crime
   (props risk clutter; detective read may beat the innocence read).
7. Cat offering a tissue / mopping as the "helper" (already in the field).
8. Cat asleep, fake-snoring beside the spill (expression sells less).
9. Cat in sunglasses, pointedly casual (cool, but innocence weaker).
10. Spill shaped as an arrow pointing at the cat (graphic, but artificial).
11. Crime-scene tape + chalk outline of the mug (funny, many small details).
12. Cat backing away, both paws up in surrender (startled, not calm).

## Why candidate 2 won

- Criterion 1 is unmistakable: calm seated house cat, big tipped mug in the
  foreground, glossy coffee spill — all dominant in frame.
- Criterion 2 gets a second story beat nobody else in the visible titles
  has: the cat is blaming the goldfish, and the goldfish's shocked face
  answers back. That accusation triangle (cat -> fish, wet paw -> spill)
  is the joke, and it needs no caption or text.
- Criterion 3: huge side-glancing eyes, flat little mouth, pointing paw —
  innocence performed, not just posed. The coffee-soaked other paw is the
  evidence that betrays the act, which is funnier than paw prints alone.
- Criterion 4: cat left, mug centre-foreground, bowl right; the pointing
  arm is a leading line across the frame; teal mug + orange fish pop
  against the grey cat and cream kitchen at thumbnail size.
- Candidate 1 was cuter and more polished but generic in this field;
  candidate 3 was clean but the loaf pose reads less "sitting calmly" and
  the right half is empty. Per the brief, polish alone does not count.

Final asset: generated square, converted to a 1024x1024 PNG under 1 MiB,
committed as `entry.png`; `main.py` verifies signature/dimensions/size and
writes `/output/entry.png`.
