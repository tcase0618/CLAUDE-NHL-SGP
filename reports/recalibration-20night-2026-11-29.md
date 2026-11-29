# 20-night calibration review (2026-11-29) — NO CHANGE APPLIED

Overall: 347 wins vs 347.8 expected over 1,235 graded parlays (z = -0.06). Bands 0-60% within 1.2 pts.
**Verdict on the 11-19 proposal (uplift 0-60% bands): REJECTED** — the early under-confidence was noise.

## New finding: lift (joint / independent) by size

| Size | Lift bucket | n | Won | Joint-expected | Indep-expected |
|---|---|---|---|---|---|
| 5 | <1.15 | 147 | 41 | 39.4 | 38.8 |
| 5 | 1.15-1.5 | 150 | 40 | 40.7 | 30.7 |
| 5 | >=1.5 | 115 | 36 | 30.1 | 18.0 |
| 8 | <1.15 | 125 | 10 | 10.4 | 10.0 |
| 8 | 1.15-1.5 | 99 | 8 | 7.3 | 5.5 |
| 8 | >=1.5 | 191 | 13 | 18.7 | 9.7 |

- 5-leg correlation is real and if anything understated (high-lift 5-legs +5.9 over joint).
- 8-leg high-lift tickets land between independence and the joint model (13 vs 18.7 / 9.7; ~-1.4 sigma):
  the model compounds correlation too much at 8 legs.

## Proposal (requires approval)
For 8-legs with lift >= 1.5, report a shrunk probability p = p_indep * lift^0.5 alongside the joint
(on this sample: 13.4 expected vs 13 actual) and use it for break-even. Leave 3- and 5-legs unchanged.
