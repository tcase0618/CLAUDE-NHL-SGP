# Back-test: model vs Polymarket win-prob gap (read-only, 2026-12-14)

Script: `research/backtest_market_gap.py` over reports/ledger.json (settled parlays, Nov 7 – Dec 13). Parlays share games, so z-scores are overstated.

```
bucket             games parlays    W    exp     z  W/exp
gap<=5               141    1239  353  341.7  0.79  1.03
gap 5-8               53     465  115  129.5 -1.63  0.89
gap>8                 42     369  115  104.7  1.31  1.10
no market quote        8      68   20   18.1  0.58  1.11

by size:
gap<=8   3-leg n= 564 W= 265 exp= 274.8 z=-0.84
gap<=8   5-leg n= 569 W= 160 exp= 148.7 z= 1.10
gap<=8   8-leg n= 571 W=  43 exp=  47.7 z=-0.72
gap>8    3-leg n= 122 W=  64 exp=  61.6 z= 0.44
gap>8    5-leg n= 123 W=  40 exp=  33.1 z= 1.42
gap>8    8-leg n= 124 W=  11 exp=   9.9 z= 0.36

directional (parlays with a team-market leg):
gap 5-8  market-side  games= 43 n= 126 W=  40 exp=  41.0 z=-0.21 W/exp=0.98
gap 5-8  model-side   games= 28 n=  75 W=  18 exp=  20.6 z=-0.71 W/exp=0.88
gap<=5   market-side  games=105 n= 286 W= 113 exp=  91.9 z= 2.84 W/exp=1.23
gap<=5   model-side   games= 86 n= 208 W=  43 exp=  60.1 z=-2.79 W/exp=0.72
gap>8    market-side  games= 37 n= 133 W=  53 exp=  47.9 z= 0.97 W/exp=1.11
gap>8    model-side   games= 13 n=  26 W=   4 exp=   5.1 z=-0.60 W/exp=0.78
```
