# Back-test: model vs Polymarket win-prob gap (read-only, refreshed 2026-12-15)

Script: `research/backtest_market_gap.py` over reports/ledger.json. Parlays share games, so z-scores are overstated.

```
bucket             games parlays    W    exp     z  W/exp
gap<=5               144    1266  361  349.2  0.81  1.03
gap 5-8               55     483  119  134.0 -1.66  0.89
gap>8                 42     369  115  104.7  1.31  1.10
no market quote        8      68   20   18.1  0.58  1.11

by size:
gap<=8   3-leg n= 579 W= 273 exp= 282.1 z=-0.76
gap<=8   5-leg n= 584 W= 163 exp= 152.2 z= 1.04
gap<=8   8-leg n= 586 W=  44 exp=  49.0 z=-0.75
gap>8    3-leg n= 122 W=  64 exp=  61.6 z= 0.44
gap>8    5-leg n= 123 W=  40 exp=  33.1 z= 1.42
gap>8    8-leg n= 124 W=  11 exp=   9.9 z= 0.36

directional (parlays with a team-market leg):
gap 5-8  market-side  games= 45 n= 133 W=  42 exp=  43.0 z=-0.20 W/exp=0.98
gap 5-8  model-side   games= 29 n=  77 W=  18 exp=  20.8 z=-0.76 W/exp=0.87
gap<=5   market-side  games=107 n= 292 W= 118 exp=  94.6 z= 3.11 W/exp=1.25
gap<=5   model-side   games= 87 n= 210 W=  44 exp=  60.9 z=-2.74 W/exp=0.72
gap>8    market-side  games= 37 n= 133 W=  53 exp=  47.9 z= 0.97 W/exp=1.11
gap>8    model-side   games= 13 n=  26 W=   4 exp=   5.1 z=-0.60 W/exp=0.78
```
