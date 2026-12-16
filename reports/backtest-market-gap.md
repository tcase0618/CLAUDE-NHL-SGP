# Back-test: model vs Polymarket win-prob gap (read-only, refreshed 2026-12-16)

Script: `research/backtest_market_gap.py` over reports/ledger.json (set BT_DATE=YYYY-MM-DD for one night). Parlays share games, so z-scores are overstated.

```
bucket             games parlays    W    exp     z  W/exp
gap<=5               145    1275  365  351.9  0.89  1.04
gap 5-8               60     528  128  145.9 -1.90  0.88
gap>8                 47     411  129  116.1  1.56  1.11
no market quote        8      68   20   18.1  0.58  1.11

by size:
gap<=8   3-leg n= 597 W= 281 exp= 290.6 z=-0.79
gap<=8   5-leg n= 602 W= 166 exp= 156.7 z= 0.88
gap<=8   8-leg n= 604 W=  46 exp=  50.5 z=-0.68
gap>8    3-leg n= 136 W=  72 exp=  68.3 z= 0.63
gap>8    5-leg n= 136 W=  44 exp=  36.9 z= 1.41
gap>8    8-leg n= 139 W=  13 exp=  10.9 z= 0.68

directional (parlays with a team-market leg):
gap 5-8  market-side  games= 49 n= 140 W=  43 exp=  44.7 z=-0.33 W/exp=0.96
gap 5-8  model-side   games= 34 n=  91 W=  22 exp=  24.8 z=-0.69 W/exp=0.89
gap<=5   market-side  games=108 n= 294 W= 118 exp=  95.2 z= 3.02 W/exp=1.24
gap<=5   model-side   games= 88 n= 212 W=  46 exp=  61.3 z=-2.48 W/exp=0.75
gap>8    market-side  games= 40 n= 148 W=  54 exp=  52.6 z= 0.26 W/exp=1.03
gap>8    model-side   games= 14 n=  29 W=   7 exp=   6.3 z= 0.34 W/exp=1.11

Night of 2026-12-16 only:
directional (parlays with a team-market leg):
gap 5-8  market-side  games=  4 n=   7 W=   2 exp=   1.6 z= 0.34 W/exp=1.21
gap 5-8  model-side   games=  5 n=  14 W=   4 exp=   4.0 z=-0.00 W/exp=1.00
gap<=5   market-side  games=  1 n=   2 W=   0 exp=   0.7 z=-1.06 W/exp=0.00
gap<=5   model-side   games=  1 n=   2 W=   2 exp=   0.5 z= 2.69 W/exp=4.36
gap>8    market-side  games=  3 n=  15 W=   1 exp=   4.7 z=-2.18 W/exp=0.21
gap>8    model-side   games=  1 n=   3 W=   3 exp=   1.2 z= 2.19 W/exp=2.54
```
