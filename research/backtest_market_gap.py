# Read-only back-test: does |model - Polymarket| > 8pts flag losing games?
import json, re, os, math, collections
ROOT = "/home/user/CLAUDE-NHL-SGP"
L = json.load(open(f"{ROOT}/reports/ledger.json"))
cache = {}
def gaps(src):
    md = os.path.join(ROOT, src[:-5] + ".md")
    if md in cache: return cache[md]
    out = {}
    if os.path.exists(md):
        cur = None
        for line in open(md):
            m = re.match(r"^## (\w+) @ (\w+)", line)
            if m: cur = (m.group(1), m.group(2)); continue
            m = re.match(r"^Model P\((\w+) win\) ([\d.]+)%.*?Polymarket: (\w+) [+-]?\d+ \((\d+)¢\), (\w+) [+-]?\d+ \((\d+)¢\)", line)
            if m and cur:
                t, p = m.group(1), float(m.group(2)) / 100
                c = {m.group(3): int(m.group(4)), m.group(5): int(m.group(6))}
                mk = c[t] / sum(c.values())
                out[cur] = (t, p, mk)
    cache[md] = out
    return out
rows = [r for r in L["parlays"] if r["status"] in ("WON", "LOST") and (not os.environ.get("BT_DATE") or r["date"] == os.environ["BT_DATE"])]
B = collections.defaultdict(lambda: [0, 0, 0.0, 0.0, set()])  # n, won, exp, var, games
for r in rows:
    a, h = r["game"].split("@")
    g = gaps(r["source"]).get((a, h))
    if not g: key = "no market quote"
    else:
        d = abs(g[1] - g[2])
        key = "gap>8" if d > .08 else "gap 5-8" if d > .05 else "gap<=5"
    b = B[key]; b[0] += 1; b[1] += r["status"] == "WON"; b[2] += r["pJoint"]; b[3] += r["pJoint"] * (1 - r["pJoint"]); b[4].add(r["game_id"])
    for s in (3, 5, 8):
        pass
print(f"{'bucket':18}{'games':>6}{'parlays':>8}{'W':>5}{'exp':>7}{'z':>6}  W/exp")
for k in ("gap<=5", "gap 5-8", "gap>8", "no market quote"):
    if k in B:
        n, w, e, v, gs = B[k]
        print(f"{k:18}{len(gs):6}{n:8}{w:5}{e:7.1f}{(w-e)/math.sqrt(v):6.2f}  {w/e:.2f}")
# by size within gap>8 vs rest
for k in ("gap<=5", "gap 5-8", "gap>8"):
    for s in (3, 5, 8):
        sel = [r for r in rows if r["size"] == s]
        pass
# per-size split
S = collections.defaultdict(lambda: [0, 0, 0.0, 0.0])
for r in rows:
    a, h = r["game"].split("@"); g = gaps(r["source"]).get((a, h))
    if not g: continue
    k = ("gap>8" if abs(g[1]-g[2]) > .08 else "gap<=8", r["size"])
    b = S[k]; b[0] += 1; b[1] += r["status"] == "WON"; b[2] += r["pJoint"]; b[3] += r["pJoint"]*(1-r["pJoint"])
print("\nby size:")
for k in sorted(S): n,w,e,v = S[k]; print(f"{k[0]:8} {k[1]}-leg n={n:4} W={w:4} exp={e:6.1f} z={(w-e)/math.sqrt(v):5.2f}")

# Directional: parlays whose team-market legs back the side the model rates ABOVE the market
print("\ndirectional (parlays with a team-market leg):")
D = collections.defaultdict(lambda: [0, 0, 0.0, 0.0, set()])
for r in rows:
    a, h = r["game"].split("@"); g = gaps(r["source"]).get((a, h))
    if not g: continue
    t, pm, mk = g
    over = t if pm > mk else (a if t == h else h)   # team the model overrates vs market
    d = abs(pm - mk)
    backs = set()
    for l in r["legs"]:
        x = l["text"]
        m = re.match(r"^(\w{3}) (?:[+-][\d.]+ puck line|moneyline|team total over)", x)
        if m: backs.add(m.group(1))
        m = re.match(r"^(\w{3}) team total under", x)
        if m: backs.add(a if m.group(1) == h else h)
    if len(backs) != 1: continue
    side = "model-side" if backs == {over} else "market-side"
    k = (("gap>8" if d > .08 else "gap 5-8" if d > .05 else "gap<=5"), side)
    b = D[k]; b[0] += 1; b[1] += r["status"] == "WON"; b[2] += r["pJoint"]; b[3] += r["pJoint"]*(1-r["pJoint"]); b[4].add(r["game_id"])
for k in sorted(D):
    n, w, e, v, gs = D[k]; print(f"{k[0]:8} {k[1]:12} games={len(gs):3} n={n:4} W={w:4} exp={e:6.1f} z={(w-e)/math.sqrt(v):5.2f} W/exp={w/e:.2f}")
