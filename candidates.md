# Product Photo Prompt Formula — candidates.md

## Round 1 — three distinct formula variants

### Variant A — "One-liner template" (compact inline slot sentence)
Formula (reusable):
```
Studio product photo of [PRODUCT with material/finish] on [SURFACE], [BACKGROUND], lit by [KEY LIGHT + direction] + [FILL], shot as if [LENS] at [ANGLE], style: [STYLE: look, color fidelity, shadow handling]. Negative: [banned elements].
```
Filled example (brushed-steel wristwatch):
```
Studio product photo of a brushed-steel wristwatch on matte black acrylic, seamless graphite-grey backdrop, lit by large softbox 45° left + white reflector right, shot as if 85mm macro at 3/4 eye level, style: clean e-commerce catalog, true-to-life colors, soft contact shadow. Negative: text, logo, hands, harsh reflections, dust.
```
- Full entry text (formula + one blank line + example), Python-measured: 652 chars, 89 words.

### Variant B — "Slot checklist" (labeled FIELD: value blocks)
Formula (reusable):
```
AI product photo formula — fill every slot:
PRODUCT: [item + material/finish]
LIGHTING: [key light type + direction] + [fill source]
BACKGROUND: [surface + backdrop color]
CAMERA: [angle] with [lens]
STYLE: [look + color fidelity + shadow handling]
NEGATIVE: [banned elements]
```
Filled example (matte ceramic coffee mug):
```
Matte ceramic coffee mug —
LIGHTING: softbox top-left, bounce card right
BACKGROUND: off-white seamless, light wood surface
CAMERA: 45° angle, 50mm lens
STYLE: bright catalog look, true colors, soft contact shadow
NEGATIVE: hands, text, clutter, glare
```
- Full entry text: 618 chars, 84 words.

### Variant C — "Mad-lib sentence" (grammatical fill-in-the-blanks)
Formula (reusable):
```
[PRODUCT, material/finish] sits on [SURFACE] before [BACKGROUND], bathed in [KEY LIGHT] with [FILL] opening the shadows, seen from [ANGLE] through a [LENS], rendered as [STYLE]; avoid [NEGATIVE].
```
Filled example (frosted-glass perfume bottle):
```
A frosted-glass perfume bottle sits on pale marble before a seamless blush backdrop, bathed in a large softbox from upper left with a white bounce card opening the shadows, seen from 45° above eye level through an 85mm lens, rendered as luxury e-commerce, crisp focus, soft contact shadow; avoid hands, text, dust, glare.
```
- Full entry text: 628 chars, 85 words.

Counts measured with Python `len()` and `str.split()` on the exact full entry text (formula + blank line + example, no trailing newline).

## Round 2 — ranking

Criteria: practicality, specificity, reusability, how completely photographic decisions are locked.

| Rank | Variant | Practicality | Specificity | Reusability | Decisions locked |
|------|---------|--------------|-------------|-------------|------------------|
| 1 | B (checklist) | highest — labeled slots, a seller can't skip a decision; copy-paste block per line | high — every field names its decision | highest — structure survives any product | all 5 locked + negative, explicitly labeled |
| 2 | A (one-liner) | high — single sentence, drops straight into any AI tool | high | high — inline slots but easy to overlook one while filling | all 5 + negative, but unlabeled |
| 3 | C (mad-lib) | medium — prettiest prose, but slots blur together; sellers may leave defaults | medium — prose hides the decisions | medium — same | all 5, weakest negative (single word "avoid") |

What to steal from the losers:
- From A: the "shot as if [LENS] at [ANGLE]" phrasing (models handle hypothetical camera talk well) and a compact one-sentence final line.
- From C: flowing grammar in the filled example (proves the checklist still yields a natural prompt) and "bathed in ... opening the shadows" lighting language.
- From B: the labeled-slot structure itself — winner.

Winner to merge: B's labeled checklist, padded with A's lens/angle phrasing and C's natural-language example rendering, plus suggested defaults for each slot so an unsure seller still gets a studio result.

## Round 3 — merged and polished final entry

Merge decisions:
- Kept B's labeled checklist (every photographic decision has an explicit slot a seller must fill).
- Stole A's "as if [lens]" hypothetical-camera phrasing for the CAMERA slot.
- Stole C's flowing filled example (proves the checklist yields a natural, paste-ready prompt).
- Added the brief's optional PROPS slot ("if space allows" — there was room) with "or none" escape so the formula never breaks on prop-less products.
- Fixed the NEGATIVE line as constants (hands, text, logos, glare, clutter) since those bans are universal for e-commerce shots; a seller gains nothing re-deciding them.
- Product example carries material AND finish ("frosted-glass, soft-touch finish") to lock that sub-slot too.

FINAL ENTRY TEXT (exact):
```
REUSABLE FILL-IN FORMULA — replace each bracket, paste as one prompt:
PRODUCT: [item + material/finish]
LIGHTING: [key light + direction] + [fill source]
BACKGROUND: [surface + seamless backdrop color]
CAMERA: [angle] as if [lens]
PROPS: [1-2 styling objects or "none"]
STYLE: [look + true-to-life color + shadow handling]
NEGATIVE: hands, text, logos, glare, clutter

FILLED — frosted-glass perfume bottle, soft-touch finish; large softbox upper left + white bounce card right; pale marble, blush seamless paper; 3/4 eye level as if 85mm; no props; luxury e-commerce, crisp focus, soft contact shadow.
```

Verification (Python `len()` / `str.split()` on the exact string above, no trailing newline):
- Characters: 602 (limit: at most 780) — PASS
- Words: 90 (limit: under 120) — PASS
- Both limits satisfied with ~23% character headroom for future edits.

## Final constraint-by-constraint verification pass

Programmatic checks (run against `main.py` source, its `ENTRY` constant, and the written `/output/entry.txt`):
- PASS — entry.txt content is byte-identical to the ENTRY constant in main.py
- PASS — 602 characters (constraint: 1-780, at most 780)
- PASS — 90 words (constraint: under 120)
- PASS — one reusable fill-in formula (bracketed slots) + one filled example on a specific small product (frosted-glass perfume bottle)
- PASS — lighting locked as slot (LIGHTING: key light + direction + fill source)
- PASS — background locked as slot (BACKGROUND: surface + seamless backdrop color)
- PASS — camera angle locked as slot (CAMERA: [angle])
- PASS — lens locked as slot (CAMERA: as if [lens])
- PASS — style locked as slot (STYLE: look + color + shadow handling)
- PASS — material/finish sub-slot present in PRODUCT
- PASS — props slot present (brief's "if space allows" — space allowed)
- PASS — negative prompt present as fixed NEGATIVE line
- PASS — main.py uses standard library only (`import os`), creates output dir if needed, falls back to local `output/` if `/output` unwritable, prints the text
- PASS — `python3 main.py` executed successfully, wrote and printed the entry

Result: all constraints satisfied. Final: 602 chars, 90 words.
