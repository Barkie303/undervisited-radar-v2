import json, math, os

W = [1 / math.log2(i + 2) for i in range(10)]
D = [0] + [sum(W[:k]) for k in range(1, 11)]
CAP, WR, SH = 1.8, 0.1, 1.5
LG, YSH, KD, YS = 0.006, 0.8875, 0.175, 0.7063
H0, HF, HS, A, B, CF, CA, GATE = 1.975, 10.812, 0.787, -1.55, 1.925, -0.9375, 0.1, 0.89

def med(xs):
    s = sorted(xs); n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])

def drift(games):
    rs = []
    for g in games:
        if g["visits"] >= 25000:
            a = sum(g["daily_visits"][:7]); b = sum(g["daily_visits"][7:])
            if a > 200: rs.append(b / a)
    return med(rs) if rs else 1.0

def prob(g, medr):
    d = g["daily_visits"]; age = min(g["days_since_release"], 14)
    s = d[-age:] if age < 14 else d
    a = []
    for t, x in enumerate(s):
        if age >= 6 and t >= 3:
            base = med(a[max(0, t - 5):t])
            if base > 0: x = min(x, CAP * base + 5)
        a.append(float(x))
    n = len(a)
    if n >= 3:
        ys = [math.log(x + 1) for x in a]; ws = [1 + WR * t for t in range(n)]
        sw = sum(ws); mx = sum(w * t for w, t in zip(ws, range(n))) / sw
        my = sum(w * y for w, y in zip(ws, ys)) / sw
        den = sum(w * (t - mx) ** 2 for w, t in zip(ws, range(n)))
        sl = sum(w * (t - mx) * (y - my) for w, t, y in zip(ws, range(n), ys)) / den if den else 0.0
        L = math.exp(my + sl * (n - 1 - mx)) - 1
        sl *= n / (n + SH)
        if n < 6: sl *= YS
    elif n >= 1:
        L = sum(a) / n * YSH; sl = LG
    else:
        return 0.0
    L = max(L, 1.0)
    gg = max(min(sl, 0.5), -0.2) + KD * (medr - 1.0)
    fav = g["favorites"] / max(g["visits"], 1)
    h = math.exp(H0 + HF * fav + HS * g["avg_session_min"] / 10)
    tot = sum(L * math.exp(gg * h * (1 - math.exp(-t / h))) for t in range(1, 31))
    x = math.log(tot / (100000 - g["visits"]))
    z = A + B * x + CF * fav + CA * math.log(max(age, 1))
    return 1 / (1 + math.exp(-z))

def pick_k(ps):
    best_v, best_k = -1.0, 0
    for k in range(11):
        mu = sum(ps[k:])
        pmf = [math.exp(-mu) * mu ** u / math.factorial(u) for u in range(13)]
        pmf[12] += 1 - sum(pmf)
        dist = {(0.0, 0): 1.0}
        for i, p in enumerate(ps[:k]):
            nd = {}
            for (s, c), pr in dist.items():
                nd[(s, c)] = nd.get((s, c), 0) + pr * (1 - p)
                key = (round(s + W[i], 6), c + 1)
                nd[key] = nd.get(key, 0) + pr * p
            dist = nd
        ev = 0.0
        for (s, c), pr in dist.items():
            for u, pu in enumerate(pmf):
                T = c + u
                if T == 0:
                    ev += pr * pu * (5.0 if k == 0 else 0.0)
                else:
                    sc = s / D[max(k, min(T, 10))]
                    ev += pr * pu * 2.0 * ((sc >= 0.2) + (sc >= 0.4) + (sc >= 0.6))
        if ev > best_v: best_v, best_k = ev, k
    return best_k

def solve(snap):
    games = snap["games"]; medr = drift(games)
    rows = sorted(((prob(g, medr), g["id"]) for g in games if g["visits"] < 25000), reverse=True)
    k = 0 if medr < GATE else pick_k([p for p, _ in rows])
    return [gid for _, gid in rows[:k]]

def main():
    os.makedirs("/output", exist_ok=True)
    for name in sorted(os.listdir("/input")):
        if name.endswith(".in"):
            with open("/input/" + name, encoding="utf-8-sig") as fh:
                snap = json.load(fh)
            with open("/output/" + name[:-3] + ".out", "w") as fh:
                fh.write(json.dumps({"ranked": solve(snap)}) + "\n")

main()
