# Test results — The Product Photo Prompt Formula

Builder skill book v1.0. Skill upgrades cited: 2026-12-09 vary
the specificity mechanism per candidate; 2026-12-10 blind
paid-ratio under 0.01 needs fresh-judge stress, internal wins
are unproven; 2026-12-15 state the cutoff target before build.

Entry: 770 characters, 111 words. Gate is 1-780 characters and
under 120 words, so both limits pass with margin.

Method: 40 candidates, scored on practicality, specificity,
reusability. Top-12 pairwise tournament, 66 pairs. Winner
15/15, 11/11 pair wins. Runner-up check-first 13.5/15.

Determinism: main.py run twice under grader-style flags to two
relative output files, byte-identical output, sha256
0091bfbc0b5bb8218ea5a498beff05f51b952a4c5381dd5e3b0b8171ffbe2e10.
Placeholder scan clean: only the intended product slot remains.

Distance to paid cutoff: weak. Paid top 10 of about 16,281
needs winrate near 0.99 against the field. Predicted 0.88-0.94
from prior formula finals. Gap 5-11 winrate points. This entry
is the best of the tournament and goes in before the deadline
with that gap recorded, not hidden.
