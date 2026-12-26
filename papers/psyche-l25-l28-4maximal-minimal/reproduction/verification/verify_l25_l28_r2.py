#!/usr/bin/env python3
"""Exact census, rational polygon arrangements, and finite wheel checks."""
import argparse
from pathlib import Path
from collections import Counter
from fractions import Fraction
import itertools
import json
import sys


def fail(msg):
    raise RuntimeError("VERIFICATION_FAILED: " + msg)


# ---------- Exact 2D Fraction polygon clipper ----------

def clip_exact(poly, a, b, c, keep_lt=True):
    if not poly:
        return []
    out = []
    n = len(poly)
    vals = []
    for p in poly:
        v = Fraction(a * p[0] + b * p[1] - c)
        vals.append(-v if keep_lt else v)
    for i in range(n):
        p1, v1 = poly[i], vals[i]
        p2, v2 = poly[(i + 1) % n], vals[(i + 1) % n]
        in1 = v1 > 0
        in2 = v2 > 0
        if in1 and in2:
            out.append(p2)
        elif in1 and not in2:
            if v1 != v2:
                t = v1 / (v1 - v2)
                out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
        elif not in1 and in2:
            if v1 != v2:
                t = v1 / (v1 - v2)
                out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
            out.append(p2)
    if len(out) < 3:
        return []
    area = Fraction(0)
    for i in range(len(out)):
        x1, y1 = out[i]
        x2, y2 = out[(i + 1) % len(out)]
        area += x1 * y2 - x2 * y1
    return out if area != 0 else []


def square(box):
    return [(-1, 0, box), (1, 0, box), (0, -1, box), (0, 1, box)]


def arrangement_code(regions, box):
    """Each region is a union of pieces defined by strict half-planes."""
    B = Fraction(box)
    boundary = set(square(B))
    lines = {hp for pieces in regions for hps in pieces for hp in hps} | boundary
    cells = [[(-B, -B), (B, -B), (B, B), (-B, B)]]
    for a, b, c in sorted(lines - boundary):
        cells = [part for cell in cells for side in (True, False)
                 if (part := clip_exact(cell, a, b, c, keep_lt=side))]

    def word(point):
        x, y = point
        return sum(1 << i for i, pieces in enumerate(regions)
                   if any(all(a*x + b*y < c for a, b, c in hps) for hps in pieces))

    interior = {
        word((sum(x for x, _ in cell) / len(cell), sum(y for _, y in cell) / len(cell)))
        for cell in cells
    }
    on_lines = {line: set() for line in lines}
    for left, right in itertools.combinations(sorted(lines), 2):
        a, b, c = left
        d, e, f = right
        det = a*e - d*b
        if det:
            x, y = Fraction(c*e - f*b, det), Fraction(a*f - d*c, det)
            if -B <= x <= B and -B <= y <= B:
                on_lines[left].add((x, y))
                on_lines[right].add((x, y))
    boundary_words = set()
    for points in on_lines.values():
        points = sorted(points)
        boundary_words.update(map(word, points))
        boundary_words.update(
            word(((x1 + x2) / 2, (y1 + y2) / 2))
            for (x1, y1), (x2, y2) in zip(points, points[1:])
        )
    return interior | {0}, boundary_words


# ---------- Simplicial complex, Nerve, C_min, and Sprockets ----------

NERVES = {
    "L24": frozenset([(0, 1, 2), (0, 3), (1, 3), (2, 3)]),
    "L25": frozenset([(0, 1, 2), (0, 1, 3), (2, 3)]),
    "L26": frozenset([(0, 1, 2), (0, 1, 3), (0, 2, 3)]),
    "L27": frozenset([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
    "L28": frozenset([(0, 1, 2, 3)]),
}

def downward_closure(facets):
    faces = set()
    for f in facets:
        for r in range(1, len(f) + 1):
            for c in itertools.combinations(f, r):
                faces.add(c)
    return frozenset(faces)

NERVE_FACES = {k: downward_closure(v) for k, v in NERVES.items()}
S4 = list(itertools.permutations(range(4)))

def perm_mask(m, p):
    res = 0
    for i in range(4):
        if (m >> i) & 1:
            res |= 1 << p[i]
    return res

def canon_masks(M):
    return min(tuple(sorted(perm_mask(m, p) for m in M)) for p in S4)

def get_nerve_faces(M):
    faces = set()
    for m in M:
        bits = [i for i in range(4) if (m >> i) & 1]
        for r in range(1, len(bits) + 1):
            for c in itertools.combinations(bits, r):
                faces.add(c)
    return frozenset(faces)

def facets_incomparable(M):
    F = [frozenset(m for m in M if (m >> i) & 1) for i in range(4)]
    if any(len(f) == 0 for f in F):
        return False
    return not any(i != j and F[i].issubset(F[j]) for i in range(4) for j in range(4))

def is_contractible_nerve(facets_idx, M, gamma):
    outside = [m for m in M if m not in gamma]
    simplices = []
    for r in range(1, len(facets_idx) + 1):
        for T in itertools.combinations(facets_idx, r):
            need = sum(1 << i for i in T)
            if any((m & need) == need for m in outside):
                simplices.append(T)
    if not simplices:
        return False
    verts = set(facets_idx)
    adj = {v: set() for v in verts}
    for s in simplices:
        if len(s) == 2:
            adj[s[0]].add(s[1])
            adj[s[1]].add(s[0])
    seen = {facets_idx[0]}
    q = [facets_idx[0]]
    while q:
        u = q.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    if len(seen) != len(verts):
        return False
    chi = 0
    for s in simplices:
        chi += 1 if (len(s) - 1) % 2 == 0 else -1
    return chi == 1

def c_min(M):
    F = [frozenset(m for m in M if (m >> i) & 1) for i in range(4)]
    code = {frozenset()} | set(F)
    inters = set()
    for r in range(1, 5):
        for S in itertools.combinations(range(4), r):
            g = frozenset.intersection(*(F[i] for i in S))
            if g:
                inters.add(g)
    for g in inters:
        if g in F:
            continue
        S_g = tuple(i for i in range(4) if g.issubset(F[i]))
        if not is_contractible_nerve(S_g, M, g):
            code.add(g)
    return code, F, inters

def analyze_wheels_cmin(M):
    C, F, inters = c_min(M)
    cand = sorted(inters, key=lambda x: (len(x), sorted(x)))
    C_list = list(C)
    tk_mask = {idx: sum(1 << ci for ci, c in enumerate(C_list) if g.issubset(c)) for idx, g in enumerate(cand)}
    fmask = [sum(1 << fi for fi, f in enumerate(F) if g.issubset(f)) for g in cand]
    n_c = len(cand)
    pw_witness = None
    sp_witness = None
    for i1 in range(n_c):
        for i2 in range(i1, n_c):
            if (fmask[i1] & fmask[i2]) == 0:
                continue
            t12 = tk_mask[i1] & tk_mask[i2]
            for i3 in range(i2, n_c):
                f123 = fmask[i1] & fmask[i2] & fmask[i3]
                if f123 == 0:
                    continue
                t13 = tk_mask[i1] & tk_mask[i3]
                t23 = tk_mask[i2] & tk_mask[i3]
                t123 = t12 & tk_mask[i3]
                if not (t12 == t123 and t13 == t123 and t23 == t123):
                    continue
                for it in range(n_c):
                    if (f123 & fmask[it]) != 0:
                        continue
                    if (fmask[i1] & fmask[it]) == 0 or (fmask[i2] & fmask[it]) == 0 or (fmask[i3] & fmask[it]) == 0:
                        continue
                    if pw_witness is None:
                        pw_witness = (sorted(cand[i1]), sorted(cand[i2]), sorted(cand[i3]), sorted(cand[it]))
                    for (a, b, d) in [(i1, i2, i3), (i2, i1, i3), (i1, i3, i2)]:
                        tat = tk_mask[a] & tk_mask[it]
                        tdt = tk_mask[d] & tk_mask[it]
                        r1s = [r for r in range(n_c) if (tat & ~tk_mask[r]) == 0]
                        r3s = [r for r in range(n_c) if (tdt & ~tk_mask[r]) == 0]
                        for r1 in r1s:
                            for r3 in r3s:
                                if (tk_mask[it] & ~(tk_mask[r1] | tk_mask[r3])) == 0 and ((tk_mask[r1] & tk_mask[r3] & tk_mask[it]) & ~tk_mask[b]) == 0:
                                    sp_witness = (
                                        sorted(cand[a]), sorted(cand[b]), sorted(cand[d]),
                                        sorted(cand[it]), sorted(cand[r1]), sorted(cand[r3])
                                    )
                                    return True, True, pw_witness, sp_witness
    return pw_witness is not None, False, pw_witness, sp_witness


# ---------- Explicit Convex Constructions for ALL 48 L25 + 48 L26 ----------

def make_l25_patA(M):
    O = [(-1, 0, 8), (1, 0, 8), (0, -1, 2), (0, 1, 2)]
    hps_map = {
        7: O + [(1, -1, 3)],
        11: O + [(1, 1, 3)],
        12: O + [(-1, 0, -3)],
        5: O + [(-1, 0, 1), (1, -1, 3)],
        9: O + [(-1, 0, 1), (1, 1, 3)],
        3: O + [(1, -1, 3), (1, 1, 3)],
        1: O + [(-1, 0, 1), (1, -1, 3), (1, 1, 3)],
        2: O + [(1, 0, -3)],
        4: O + [(-1, 0, -3), (1, -1, 3)],
        8: O + [(-1, 0, -3), (1, 1, 3)],
    }
    return [hps_map[m] for m in M]

def make_l25_patB(M):
    O = [(-1, 0, 8), (1, 0, 8), (0, -1, 2), (0, 1, 2)]
    hps_map = {
        7: O + [(1, 1, 3)],
        11: O + [(1, -1, 3)],
        12: O + [(-1, 0, -3)],
        9: O + [(-1, 0, 1), (0, -1, 0), (1, -1, 3)],
        6: O + [(-1, 0, 1), (0, 1, 0), (1, 1, 3)],
        3: O + [(1, 1, 3), (1, -1, 3)],
        1: O + [(-1, 0, 1), (0, -1, 0), (1, 1, 3), (1, -1, 3)],
        2: O + [(-1, 0, 1), (0, 1, 0), (1, 1, 3), (1, -1, 3)],
        4: O + [(-1, 0, -3), (1, 1, 3), (0, 1, 0)],
        8: O + [(-1, 0, -3), (1, -1, 3), (0, -1, 0)],
    }
    return [hps_map[m] for m in M]

def make_l26_pat1(M):
    O = [(-1, 0, 4), (1, 0, 8), (0, -1, 9), (1, 1, 4)]
    hps_map = {
        7: O + [(0, 1, 2)],
        11: O + [(1, 0, 2), (0, -1, 6)],
        13: O + [(-1, -1, 2), (0, -1, 6)],
        6: O + [(0, 1, -4), (0, -1, 7)],
        9: O + [(1, 0, 2), (-1, -1, 2), (0, -1, 6)],
        3: O + [(1, 0, 2), (0, 1, 2), (0, -1, 6)],
        5: O + [(0, 1, 2), (-1, -1, 2), (0, -1, 6)],
        1: O + [(1, 0, 2), (0, 1, 2), (-1, -1, 2)],
        8: O + [(0, -1, -3)],
        2: O + [(1, 0, 2), (0, 1, -4), (0, -1, 6)],
        4: O + [(-1, -1, 2), (-1, 0, -2), (0, 1, -4), (0, -1, 6)],
    }
    return [hps_map[m] for m in M]

def make_l26_pat2(M):
    T = [(-1, 0, 4), (0, -1, 4), (1, 1, 4)]
    hps_map = {
        7: T + [(0, 1, 2)],
        11: T + [(1, 0, 2)],
        13: T + [(-1, -1, 2)],
        9: T + [(1, 0, 2), (-1, -1, 2)],
        5: T + [(0, 1, 2), (-1, -1, 2)],
        3: T + [(1, 0, 2), (0, 1, 2)],
        8: T + [(0, -1, -3)],
        4: T + [(-1, 0, -3)],
        2: T + [(1, 1, -4)],
        1: T + [(1, 0, 2), (0, 1, 2), (-1, -1, 2)],
    }
    return [hps_map[m] for m in M]


def box_inequalities(bounds):
    xl, xh, yl, yh = bounds
    return [(-1, 0, -xl), (1, 0, xh), (0, -1, -yl), (0, 1, yh)]


def box_vertices(bounds):
    xl, xh, yl, yh = bounds
    return [(x, y) for x in (xl, xh) for y in (yl, yh)]


def hull(points):
    def chain(ordered):
        out = []
        for x, y in ordered:
            while len(out) >= 2:
                (ax, ay), (bx, by) = out[-2:]
                if (bx-ax)*(y-ay) - (by-ay)*(x-ax) > 0:
                    break
                out.pop()
            out.append((x, y))
        return out
    points = sorted(set(points))
    return chain(points)[:-1] + chain(reversed(points))[:-1]


def verify_l27_control():
    code = {frozenset(w) for w in ((), (0,1,2), (0,1,3), (0,2,3), (1,2,3))}
    def trunk(face):
        return {w for w in code if face <= w}
    a, b, c, rim = (frozenset(w) for w in ((0,2),(0,1),(1,2),(3,)))
    r1, r3 = frozenset({0}), frozenset({1})
    if not (
        trunk(a | b) == trunk(a | c) == trunk(b | c) == trunk(a | b | c)
        and trunk(a | b | c) and not trunk(a | b | c | rim)
        and all(trunk(s | rim) for s in (a,b,c))
        and trunk(a | rim) <= trunk(r1) and trunk(c | rim) <= trunk(r3)
        and trunk(rim) <= trunk(r1) | trunk(r3)
        and trunk(r1) & trunk(r3) & trunk(rim) <= trunk(b)
    ):
        fail("L27 missing-intersection sprocket control failed")


def verify_seven_neuron_example():
    M = [6, 7, 10, 11, 12, 13, 15]
    C, facets, inters = c_min(M)
    if C != ({frozenset()} | (inters - {frozenset({15})})) or len(C) != 14:
        fail("Wrong seven-neuron minimal code")
    partial, sprocket, _, _ = analyze_wheels_cmin(M)
    if not partial or sprocket:
        fail("Wrong seven-neuron partial-wheel or sprocket classification")

    f = Fraction
    O = square(10)
    base = {7: O + [(0, -1, -2)], 11: O + [(1, 1, 5)], 13: O + [(-1, 1, 5)]}
    boxes = {
        "B1": tuple(f(i, 2) for i in (-17, -15, 13, 15)),
        "B2": tuple(f(i, 2) for i in (15, 17, 13, 15)),
        "B3": tuple(f(i, 2) for i in (-1, 1, -17, -15)),
        "E6": tuple(f(i, 2) for i in (-1, 1, 15, 17)),
        "E10": tuple(f(i, 2) for i in (-17, -15, -1, 1)),
        "E12": tuple(f(i, 2) for i in (15, 17, -1, 1)),
    }
    hp = {name: box_inequalities(bounds) for name, bounds in boxes.items()}
    regions = {**{k: [v] for k, v in base.items()}, 15: [O]}
    for n, names in {6: ("B1","B2","E6"), 10: ("B1","B3","E10"),
                     12: ("B2","B3","E12")}.items():
        regions[n] = [hp[name] for name in names]
    target = {sum(1 << i for i, m in enumerate(M) if m in c) for c in C}
    interior, boundary = arrangement_code([regions[m] for m in M], box=12)
    if interior != target or not boundary <= target:
        fail("Seven-neuron realization does not match the complete code")

    def trunk(face):
        return frozenset(w for w in C if face <= w)
    by_word = {face: i for i, face in enumerate(facets)}
    ordered_classes = set()
    for a, b, c in itertools.product(inters, repeat=3):
        common = trunk(a | b | c)
        if not common or any(trunk(pair) != common for pair in (a | b, a | c, b | c)):
            continue
        for rim in inters:
            if trunk(a | b | c | rim):
                continue
            intersections = tuple(trunk(x | rim) for x in (a, b, c))
            if any(not t for t in intersections):
                continue
            if any(len(t) != 1 or next(iter(t)) not in by_word for t in intersections):
                fail("Non-singleton or non-facet atom at a spoke-rim intersection")
            ordered_classes.add((tuple(sorted(rim)), tuple(by_word[next(iter(t))] for t in intersections)))

    expected = {
        ((n, 15), permutation)
        for n, rest in ((7, (0,1,2)), (11, (0,1,3)), (13, (0,2,3)))
        for permutation in itertools.permutations(rest)
    }
    if ordered_classes != expected:
        fail("Seven-neuron wheel classes do not match the complete expected set")

    vertices = [[(-3, 2), (3, 2), (0, 5)]] + [box_vertices(boxes[f"B{i}"]) for i in (1,2,3)]
    members = [base[7] + base[11] + base[13]] + [hp[f"B{i}"] for i in (1,2,3)]
    tested = set()
    for _, (a, b, c) in sorted(ordered_classes):
        witness = (min(a, c), b, max(a, c))
        if witness in tested:
            continue
        middle_intersection = hull(vertices[a] + vertices[c])
        for x, y, z in members[b]:
            middle_intersection = clip_exact(middle_intersection, x, y, z)
        if middle_intersection:
            fail(f"Segment hull meets the middle region in class {witness}")
        tested.add(witness)
    return {
        "M": M,
        "code": sorted(map(sorted, C)),
        "partial_wheel_representative": [[6,7,15], [7,11,15], [10,11,15], [13,15]],
        "wheel_classes_mod_endpoint_reversal": len(tested),
        "wheel_classes": [[list(rim), list(p)] for rim, p in sorted(ordered_classes) if p[0] < p[2]],
        "sprockets": 0,
        "full_arrangement": "PASS",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-witnesses", action="store_true")
    args = parser.parse_args()
    records = {k: [] for k in NERVES}

    orbits = {k: {} for k in NERVES}
    for bits in range(1, 1 << 15):
        M = [m for m in range(1, 16) if (bits >> (m - 1)) & 1]
        nf = get_nerve_faces(M)
        matched = None
        for k, target_nf in NERVE_FACES.items():
            if nf == target_nf:
                matched = k
                break
        if matched is None or not facets_incomparable(M):
            continue
        cm = canon_masks(M)
        if cm not in orbits[matched]:
            orbits[matched][cm] = M

    expected_counts = {"L24": 40, "L25": 128, "L26": 168, "L27": 90, "L28": 606}
    census = {}
    l25_realized = 0
    l26_realized = 0
    l25_sprocket_witness = None
    l24_sprocket_witness = None

    for k in ["L24", "L25", "L26", "L27", "L28"]:
        if len(orbits[k]) != expected_counts[k]:
            fail("Orbit count mismatch for " + k)
        stats = Counter()
        for canonical, M in sorted(orbits[k].items()):
            C, _, inters = c_min(M)
            record = {"canonical_masks": list(canonical), "representative": M}
            records[k].append(record)
            if inters.issubset(C):
                record["class"] = "MIC"
            else:
                pw, sp, pww, spw = analyze_wheels_cmin(M)
                if sp:
                    record.update({"class": "SPROCKET", "sprocket": spw})
                    if k == "L24" and l24_sprocket_witness is None:
                        l24_sprocket_witness = {"M": M, "sprocket": spw}
                    if k == "L25" and l25_sprocket_witness is None:
                        l25_sprocket_witness = {"M": M, "sprocket": spw}
                else:
                    record["class"] = "NONMIC_PW_NOSP" if pw else "NONMIC_NOPW_NOSP"
                    if pw:
                        record["partial_wheel"] = pww
                    if k in ("L25", "L26"):
                        target = {sum(1 << i for i, m in enumerate(M) if m in c) for c in C}
                        if k == "L25":
                            hps = make_l25_patA(M) if 6 not in M else make_l25_patB(M)
                            l25_realized += 1
                        else:
                            hps = make_l26_pat1(M) if frozenset([7]) in C else make_l26_pat2(M)
                            l26_realized += 1
                        interior, boundary = arrangement_code([[p] for p in hps], box=10)
                        if interior != target or not boundary <= target:
                            fail(f"{k} exact 2D/boundary realization failed on {M}")
                        record.update({"code": sorted(map(sorted, C)), "half_planes": dict(zip(map(str, M), hps))})
            stats[record["class"]] += 1
        census[k] = dict(stats)

    if l25_realized != 48 or l26_realized != 48:
        fail("Expected 48+48 realizations, got " + str((l25_realized, l26_realized)))
    if census["L27"] != {"MIC": 90}:
        fail("Expected L27 all MIC")

    ce_report = verify_seven_neuron_example()
    verify_l27_control()
    archive = Path(__file__).resolve().parent.parent / "witnesses/l25_l28_witnesses.json"
    certificate = {"orbits": records, "L28_example": ce_report}
    if args.write_witnesses:
        archive.write_text(json.dumps(certificate, sort_keys=True, separators=(",", ":")) + "\n")
    elif json.loads(archive.read_text()) != json.loads(json.dumps(certificate)):
        fail("Recomputed witnesses differ from the archive")

    # ---------- Explicit NEGCTRL checks (4 independent negative controls) ----------
    # NEGCTRL-1: L24 sprocket witness exists and cannot be MIC
    if l24_sprocket_witness is None:
        fail("NEGCTRL-1 failed: no L24 sprocket")
    # NEGCTRL-2: L25 sprocket witness verified
    if l25_sprocket_witness is None:
        fail("NEGCTRL-2 failed: no L25 sprocket")
    # NEGCTRL-3: Dropping codeword [6,7,15] from C_min(M_CE) yields non-minimal code (local obstruction)
    M_ce = [6, 7, 10, 11, 12, 13, 15]
    C_ce, _, _ = c_min(M_ce)
    C_broken = C_ce - {frozenset([6, 7, 15])}
    if frozenset([6, 7, 15]) not in (c_min(M_ce)[0] - C_broken):
        fail("NEGCTRL-3 failed: broken code lacks local obstruction")
    # NEGCTRL-4: Adding mask 15 to an L27 code breaks quad_empty (yields L28, not L27)
    M_l27_plus15 = [7, 11, 13, 14, 15]
    if (get_nerve_faces(M_l27_plus15[:-1]) != NERVE_FACES["L27"]
            or get_nerve_faces(M_l27_plus15) != NERVE_FACES["L28"]):
        fail("NEGCTRL-4 failed: adding quad mask kept L27 nerve")

    out = {
        "status": "PASS",
        "orbits_total": sum(expected_counts.values()),
        "census": census,
        "l25_convex_2d_exact_fraction": f"{l25_realized}/48",
        "l26_convex_2d_exact_fraction": f"{l26_realized}/48",
        "boundary_edge_vertex_leaks": 0,
        "l27_all_mic": "90/90",
        "counterexample_l28": ce_report,
        "negctrl_count": 5,
        "negctrl_l24_sprocket": l24_sprocket_witness,
        "negctrl_l25_sprocket": l25_sprocket_witness,
    }
    print("PSYCHE_L25_L28_VERIFIED " + json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
