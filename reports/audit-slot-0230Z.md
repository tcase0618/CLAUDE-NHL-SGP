# Parlay audit — slot-0230Z.json
Audited 2026-12-10T10:47:50.168244+00:00 against official NHL data · model v20261106-224110

**Parlays:** 7 won · 1 lost · 0 pending · 1 void/reprice (of 9)

| Size | Settled | Won | Expected wins (model) | Hit rate | Mean model P | Brier joint | Brier indep |
|---|---|---|---|---|---|---|---|
| 3 | 3 | 3 | 1.60 | 100% | 53.4% | 0.218 | 0.219 |
| 5 | 3 | 3 | 1.03 | 100% | 34.4% | 0.434 | 0.546 |
| 8 | 2 | 1 | 0.25 | 50% | 12.5% | 0.363 | 0.421 |

**Settled legs:** 45/47 won vs 35.4 expected by the model.

_Small samples: a single night cannot validate or refute the model — compare against the 24,535-combination historical validation._

## SJS @ LAK — SJS 3 @ LAK 6 · OFF (REG)
**3-leg A · 3E Game script** — model 53.6% · break-even -104 → **WON**
- ✅ J. Trouba 1+ blocked shot (model 83%) — actual: 1
- ✅ D. Nurse 1+ blocked shot (model 83%) — actual: 2
- ✅ LAK +1.5 puck line (model 78%) — actual: 3

**3-leg B · 3D Cross-team scenario** — model 56.3% · break-even -115 → **WON**
- ✅ J. Trouba 1+ blocked shot (model 83%) — actual: 1
- ✅ D. Nurse 1+ blocked shot (model 83%) — actual: 2
- ✅ B. Clarke 1+ blocked shot (model 81%) — actual: 3

**3-leg C · 3A Shot-volume structure** — model 50.4% · break-even +116 → **WON**
- ✅ M. Celebrini 2+ SOG (model 82%) — actual: 2
- ✅ A. Laferriere 2+ SOG (model 80%) — actual: 2
- ✅ A. Panarin 2+ SOG (model 76%) — actual: 3

**5-leg A · 5A Five-on-five offensive environment** — model 25.9% · break-even +325 → **WON**
- ✅ A. Laferriere 2+ SOG (model 80%) — actual: 2
- ✅ A. Panarin 2+ SOG (model 76%) — actual: 3
- ✅ A. Panarin 1+ point (model 75%) — actual: 2
- ✅ A. Kempe 2+ SOG (model 74%) — actual: 4
- ✅ A. Kempe 1+ point (model 62%) — actual: 1

**5-leg B · 5F Game script** — model 38.2% · break-even +181 → **WON**
- ✅ LAK +1.5 puck line (model 78%) — actual: 3
- ✅ LAK team total over 2.5 (model 73%) — actual: 6
- ✅ A. Panarin 1+ point (model 75%) — actual: 2
- ✅ M. Anderson 1+ blocked shot (model 82%) — actual: 1
- ✅ B. Clarke 1+ blocked shot (model 81%) — actual: 3

**5-leg C · 5F Game script** — model 39.1% · break-even +174 → **WON**
- ✅ LAK +1.5 puck line (model 78%) — actual: 3
- ✅ LAK team total over 2.5 (model 73%) — actual: 6
- ✅ A. Panarin 1+ point (model 75%) — actual: 2
- ✅ D. Nurse 1+ blocked shot (model 83%) — actual: 2
- ✅ J. Trouba 1+ blocked shot (model 83%) — actual: 1

**8-leg A · 8A Shot-dominant game** — model 9.3% · break-even +1160 → **VOID-REPRICE**
- ✅ M. Celebrini 2+ SOG (model 82%) — actual: 2
- ✅ A. Laferriere 2+ SOG (model 80%) — actual: 2
- ⚪ A. Nedeljkovic 23+ saves (model 73%) — actual: n/a
- ✅ A. Panarin 2+ SOG (model 76%) — actual: 3
- ✅ A. Kempe 2+ SOG (model 74%) — actual: 4
- ✅ K. Fiala 2+ SOG (model 68%) — actual: 3
- ✅ Q. Byfield 2+ SOG (model 61%) — actual: 3
- ✅ W. Smith 2+ SOG (model 62%) — actual: 2

**8-leg B · 8G Game script** — model 15.3% · break-even +817 → **WON**
- ✅ M. Anderson 1+ blocked shot (model 82%) — actual: 1
- ✅ M. Celebrini 2+ SOG (model 82%) — actual: 2
- ✅ B. Clarke 1+ blocked shot (model 81%) — actual: 3
- ✅ LAK team total over 2.5 (model 73%) — actual: 6
- ✅ Game total over 5.5 (model 66%) — actual: 9
- ✅ A. Kempe 2+ SOG (model 74%) — actual: 4
- ✅ A. Kempe 1+ point (model 62%) — actual: 1
- ✅ M. Celebrini 1+ point (model 70%) — actual: 1

**8-leg C · 8G Game script** — model 9.7% · break-even +1092 → **LOST**
- ✅ M. Anderson 1+ blocked shot (model 82%) — actual: 1
- ✅ M. Celebrini 1+ point (model 70%) — actual: 1
- ✅ Game total over 5.5 (model 66%) — actual: 9
- ✅ SJS team total over 2.5 (model 60%) — actual: 3
- ❌ L. Cagnoni 1+ blocked shot (model 75%) — actual: 0
- ❌ M. Kesselring 1+ blocked shot (model 72%) — actual: 0
- ✅ D. Doughty 1+ blocked shot (model 71%) — actual: 1
- ✅ S. Dickinson 1+ blocked shot (model 72%) — actual: 1

