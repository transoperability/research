"""W37 v0.2 — pruned exact unsigned-angle GAR. Same verdicts as v0.1 (H74 w37_angle.py),
depth-first over the angle-tree reflection patterns with three EXACT prunes:
 (1) a non-tree angle is checked as soon as both its edges have directions (d_e.d_f must equal u_e.u_f),
 (2) each closed cycle adds 2 rows to an incrementally kept RREF in the lambda's; a lambda forced to 0 -> prune,
 (3) two lambda's forced negatively proportional -> prune (they must share a sign).
Every prune removes only branches that contain no valid realization, so a GAR verdict covers all patterns."""
import sys, os
from fractions import Fraction as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "H74_W37_UNSIGNED_ANGLE_EXACT"))
from w37_angle import Frame, ref, mul, app, I2, similar


def add_row(rows, new):
    """rows: list of (pivot, dict) in RREF; returns new list (copy) or None if new row reduces to 0 (no change)."""
    r = dict(new)
    for p, R in rows:
        c = r.get(p)
        if c:
            for k, v in R.items():
                r[k] = r.get(k, 0) - c * v
    r = {k: v for k, v in r.items() if v != 0}
    if not r:
        return rows
    p = min(r)
    pv = r[p]
    r = {k: v / pv for k, v in r.items()}
    out = []
    for q, R in rows:
        c = R.get(p)
        if c:
            R = {k: R.get(k, 0) - c * r.get(k, 0) for k in set(R) | set(r)}
            R = {k: v for k, v in R.items() if v != 0}
        out.append((q, R))
    out.append((p, r))
    return out


def prune_reason(rows, assigned):
    piv = {p for p, _ in rows}
    free = [k for k in assigned if k not in piv]
    seen = {}
    vecs = []
    for p, R in rows:
        vecs.append((p, tuple(-R.get(f, 0) for f in free)))
    for f in free:
        vecs.append((f, tuple(F(1) if g == f else F(0) for g in free)))
    for k, v in vecs:
        nz = next((x for x in v if x != 0), None)
        if nz is None:
            return "zero"
        key = tuple(x / abs(nz) * (1 if nz > 0 else -1) for x in v)
        s = 1 if nz > 0 else -1
        if key in seen and seen[key] != s:
            return "sign"
        seen.setdefault(key, s)
    return None


class Pruned(Frame):
    def gar_pruned(self, T, limit_nodes=None):
        at = self.angle_tree(T)
        if at is None:
            return {"verdict": "OUT_OF_SCOPE"}
        order, parent, extra = at
        m = len(self.edges)
        pos = {e: i for i, e in enumerate(order)}
        # extra angle checks keyed by the later position
        checks = {}
        for (i, j, k) in extra:
            e, f = self.eid[(i, j)][0], self.eid[(j, k)][0]
            checks.setdefault(max(pos[e], pos[f]), []).append((e, f))
        # pattern-independent cycle structure along the order
        comp, pot = {}, {}
        cyc_at = {}
        for t, k in enumerate(order):
            a, b = self.edges[k]
            if a not in comp and b not in comp:
                comp[a] = comp[b] = a
                pot[a], pot[b] = {}, {k: 1}
            elif b not in comp:
                comp[b] = comp[a]
                pot[b] = dict(pot[a]); pot[b][k] = pot[b].get(k, 0) + 1
            elif a not in comp:
                comp[a] = comp[b]
                pot[a] = dict(pot[b]); pot[a][k] = pot[a].get(k, 0) - 1
            elif comp[a] != comp[b]:
                cb, base_b, base_a = comp[b], dict(pot[b]), dict(pot[a])
                for v in [v for v in comp if comp[v] == cb]:
                    nv = dict(pot[v])
                    for kk, s in base_b.items(): nv[kk] = nv.get(kk, 0) - s
                    for kk, s in base_a.items(): nv[kk] = nv.get(kk, 0) + s
                    nv[k] = nv.get(k, 0) + 1
                    pot[v] = {x: y for x, y in nv.items() if y}
                    comp[v] = comp[a]
            else:
                c = dict(pot[b])
                for kk, s in pot[a].items(): c[kk] = c.get(kk, 0) - s
                c[k] = c.get(k, 0) - 1
                cyc_at.setdefault(t, []).append({x: y for x, y in c.items() if y})
        self.D = [None] * m
        O = [None] * m
        stats = {"nodes": 0, "pruned_angle": 0, "pruned_zero": 0, "pruned_sign": 0, "leaves": 0}
        found = {"witness": None, "undecided": [], "similar": 0, "flex": False}

        def leaf(rows):
            stats["leaves"] += 1
            piv = {p for p, _ in rows}
            free = [k for k in range(m) if k not in piv]
            ident = all(O[k] == I2 for k in range(m))
            if len(free) > 1:
                if ident:
                    found["flex"] = True
                else:
                    found["undecided"].append(len(free))
                return
            f = free[0]
            lam = [F(0)] * m
            lam[f] = F(1)
            for p, R in rows:
                lam[p] = -R.get(f, 0)
            if any(x == 0 for x in lam) or not (all(x > 0 for x in lam) or all(x < 0 for x in lam)):
                return
            q = self.realize(lam)
            if similar(self.p, q):
                found["similar"] += 1
            elif found["witness"] is None:
                found["witness"] = q

        def dfs(t, rows):
            if found["witness"] is not None or found["flex"]:
                return
            if limit_nodes and stats["nodes"] > limit_nodes:
                raise TimeoutError
            stats["nodes"] += 1
            k = order[t]
            if t == 0:
                choices = [I2]
            else:
                e = parent[k]
                A, B = O[e], mul(O[e], ref(self.u[e]))
                choices = [A] if app(A, self.u[k]) == app(B, self.u[k]) else [A, B]
            for Ok in choices:
                O[k] = Ok
                self.D[k] = app(Ok, self.u[k])
                bad = False
                for e1, f1 in checks.get(t, []):
                    d1, d2 = self.D[e1], self.D[f1]
                    u1, u2 = self.u[e1], self.u[f1]
                    if d1[0] * d2[0] + d1[1] * d2[1] != u1[0] * u2[0] + u1[1] * u2[1]:
                        bad = True
                        break
                if bad:
                    stats["pruned_angle"] += 1
                    continue
                nrows = rows
                for c in cyc_at.get(t, []):
                    nrows = add_row(nrows, {kk: s * self.D[kk][0] for kk, s in c.items() if self.D[kk][0]})
                    nrows = add_row(nrows, {kk: s * self.D[kk][1] for kk, s in c.items() if self.D[kk][1]})
                if t in cyc_at:
                    why = prune_reason(nrows, order[:t + 1])
                    if why:
                        stats["pruned_" + why] += 1
                        continue
                if t == m - 1:
                    leaf(nrows)
                else:
                    dfs(t + 1, nrows)
            O[k] = None

        sys.setrecursionlimit(10000)
        try:
            dfs(0, [])
        except TimeoutError:
            return {"verdict": "TIMEOUT", "stats": stats}
        if found["flex"]:
            return {"verdict": "NOT_GAR", "why": "flex", "stats": stats}
        if found["witness"] is not None:
            return {"verdict": "NOT_GAR", "witness": found["witness"], "stats": stats}
        if found["undecided"]:
            return {"verdict": "UNDECIDED", "dims": found["undecided"], "stats": stats}
        return {"verdict": "GAR", "similar_solutions": found["similar"], "stats": stats}
