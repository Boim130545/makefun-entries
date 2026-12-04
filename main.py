import json, os, sys, urllib.request, urllib.error

E = os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F = "abcdefgh"

def post(path, body):
    req = urllib.request.Request(E + path, data=json.dumps(body).encode(), headers={"content-type": "application/json"})
    try:
        with urllib.request.urlopen(req) as res: return json.load(res)
    except urllib.error.HTTPError as e:
        sys.exit(f"{path}: HTTP {e.code} {e.read().decode(errors='replace')}")

def to_rf(i):
    r = i // 4
    return r, (i % 4) * 2 + (r % 2)

def from_rf(r, f):
    return r * 4 + f // 2 if 0 <= r < 8 and 0 <= f < 8 and (r + f) % 2 == 0 else None

def sq(i):
    r, f = to_rf(i)
    return F[f] + str(r + 1)

def idx(s):
    return int(s[1]) * 4 - 4 + F.index(s[0]) // 2

def apply(b, m):
    b = list(b)
    s = [idx(m[i:i+2]) for i in range(0, len(m), 2)]
    p = b[s[0]]
    b[s[0]] = '.'
    for i in range(len(s)-1):
        r1, f1 = to_rf(s[i]); r2, f2 = to_rf(s[i+1])
        if abs(r1-r2) == 2: b[from_rf((r1+r2)//2, (f1+f2)//2)] = '.'
    if (p == 'b' and s[-1] > 27) or (p == 'w' and s[-1] < 4): p = p.upper()
    b[s[-1]] = p
    return "".join(b)

def gen(b, t):
    res = []
    def jm(i, p, path, cur):
        r, f = to_rf(i)
        found = 0
        dirs = [(1,1),(1,-1),(-1,1),(-1,-1)] if p.isupper() else [(1,1),(1,-1)] if p=='b' else [(-1,1),(-1,-1)]
        for dr, df in dirs:
            m, d = from_rf(r+dr, f+df), from_rf(r+2*dr, f+2*df)
            if d is not None and cur[d] == '.' and cur[m] != '.' and cur[m].lower() != t:
                nb = list(cur); nb[i]=nb[m]='.'; nb[d]=p
                np = p.upper() if (p=='b' and d>27) or (p=='w' and d<4) else p
                if np != p: res.append(path+[d]); found = 1
                else:
                    if not jm(d, np, path+[d], "".join(nb)): res.append(path+[d])
                    found = 1
        return found
    for i in range(32):
        if b[i].lower() == t: jm(i, b[i], [i], b)
    if res: return ["".join(sq(x) for x in p) for p in res]
    for i in range(32):
        p = b[i]
        if p.lower() == t:
            r, f = to_rf(i)
            dirs = [(1,1),(1,-1),(-1,1),(-1,-1)] if p.isupper() else [(1,1),(1,-1)] if p=='b' else [(-1,1),(-1,-1)]
            for dr, df in dirs:
                d = from_rf(r+dr, f+df)
                if d is not None and b[d] == '.': res.append(sq(i)+sq(d))
    return res

def ev(b, t):
    s = 0
    for i in range(32):
        p = b[i]
        if p == '.': continue
        r, f = to_rf(i)
        c = p.lower()
        v = 160 if p.isupper() else 100 + (r if c == 'b' else 7-r) * 5
        if not p.isupper() and (r == 0 if c == 'b' else r == 7): v += 20
        if 2 <= r <= 5 and 2 <= f <= 5: v += 10
        s += v if c == t else -v
    return s

N = 0
def ab(b, t, d, a, bt):
    global N
    N += 1
    if d == 0: return ev(b, t)
    ms = gen(b, t)
    if not ms: return -10000
    best = -1e9
    for m in sorted(ms, key=len, reverse=True):
        s = -ab(apply(b, m), 'w' if t=='b' else 'b', d-1, -bt, -a)
        if s > best: best = s
        if s > a: a = s
        if a >= bt: break
    return best

def choose(b_str, legal):
    global N
    N = 0
    t = b_str[idx(legal[0][:2])].lower()
    best_m = legal[0]
    for d in range(1, 15):
        curr_best = -2e9
        temp_m = best_m
        for m in sorted(legal, key=len, reverse=True):
            s = -ab(apply(b_str, m), 'w' if t=='b' else 'b', d-1, -2e9, -curr_best)
            if s > curr_best:
                curr_best = s
                temp_m = m
        best_m = temp_m
        if N > 20000: break
    return best_m

while True:
    g = post("/game", {})
    if g["status"] == "done": break
    while g["status"] == "your_move":
        g = post("/move", {"game": g["game"], "move": choose(g["position"].split()[0], g["legal_moves"])})
    print(f"game {g['game']}: {g['outcome']} {g.get('wins')}/{g.get('draws')}/{g.get('losses')}", file=sys.stderr)
