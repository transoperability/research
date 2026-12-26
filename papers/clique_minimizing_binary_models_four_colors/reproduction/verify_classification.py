"""Enumerate the four-color classification using exact integer comparisons."""
import csv
import sys
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, lcm, prod


def canon(matrix):
    n = len(matrix)
    return min(tuple(matrix[p[i]][p[j]] for i in range(n) for j in range(i, n))
               for p in permutations(range(n)))


def lift(matrix, label):
    idx = [*range(len(matrix)), label]
    return [[matrix[i][j] for j in idx] for i in idx]


def graph(edges, loops=()):
    edge_set = {tuple(sorted(e)) for e in edges}
    return [[int(i in loops) if i == j else int(tuple(sorted((i, j))) in edge_set)
             for j in range(4)] for i in range(4)]


hb = [[0, 0, 1], [0, 1, 1], [1, 1, 1]]
proven = {
    "isolated+HB": [[0]*4] + [[0] + r for r in hb],
    **{f"clone{i}": lift(hb, i) for i in range(3)},
    "D2": graph([(0, 2), (1, 3), (2, 3)], (2, 3)),
    "2K2": graph([(0, 1), (2, 3)]),
    "P4": graph([(0, 1), (1, 2), (2, 3)]),
    "C7_like": [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1], [1, 1, 1, 1]],
    "half_graph": [[int(i+j >= 3) for j in range(4)] for i in range(4)],
    "Paw": graph([(0, 3), (1, 2), (1, 3), (2, 3)]),
    "P4_1loop": graph([(0, 3), (1, 2), (2, 3)], (3,)),
}
refute = {
    "08": [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 1], [1, 1, 1, 0]],
    "11": [[0, 0, 1, 1], [0, 0, 1, 1], [1, 1, 1, 0], [1, 1, 0, 1]],
    "12": [[0, 0, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 0]],
    "13": [[0, 0, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 1]],
    "14": [[0, 0, 1, 1], [0, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]],
}
weighted_join = [[0, 0, 1, 1], [0, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 1]]

candidates = {canon(m): k for k, m in proven.items()}
refuted = {canon(m): k for k, m in refute.items()}
join_key = canon(weighted_join)
if len(candidates) != 11 or len(refuted) != 5 or set(candidates) & set(refuted):
    raise ValueError("unexpected orbit identity overlap")
if join_key in candidates or join_key in refuted:
    raise ValueError("join orbit overlaps a listed orbit")
actual_mass = {k: len({tuple(m[p[i]][p[j]] for i in range(4) for j in range(i, 4))
                          for p in permutations(range(4))}) for k, m in proven.items()}
if sum(actual_mass.values()) != 159:
    raise ValueError(actual_mass)

cycle = [(0,1),(1,2),(2,3),(3,4),(0,4)]
test_names = ("P3", "K1,3", "paw", "P4", "C5", "K1,4")
tests = [(3, [(0, 1), (1, 2)]), (4, [(0, i) for i in range(1, 4)]),
         (4, [(0, 1), (1, 2), (0, 2), (0, 3)]),
         (4, [(0, 1), (1, 2), (2, 3)]), (5, cycle),
         (5, [(0, i) for i in range(1, 5)])]


def permutation_sign(p):
    return (-1)**sum(i > j for i, j in combinations(p, 2))


def positive_eigenvalues(m):
    # Coefficients are alternating sums of principal minors.
    # For a real-rooted polynomial, Descartes gives the exact positive root count.
    coefficients = [1]
    for k in range(1, 5):
        minors = sum(
            sum(permutation_sign(order)*prod(m[r][c] for r,c in zip(indices,order))
                for order in permutations(indices))
            for indices in combinations(range(4),k))
        coefficients.append((-1)**k*minors)
    nonzero = [c for c in coefficients if c]
    return sum(a*b < 0 for a,b in zip(nonzero,nonzero[1:]))


def clique_count(size, m, leaf_power=0):
    # A sorted multiset contributes its multinomial number of labeled assignments.
    degree = list(map(sum,m))
    total = 0
    for multiset in combinations_with_replacement(range(4), size):
        if all(m[u][v] for u,v in combinations(multiset,2)):
            divisor = prod(factorial(multiset.count(c)) for c in set(multiset))
            total += factorial(size)//divisor*prod(degree[c]**leaf_power for c in multiset)
    return total


def passes(degrees, h, m):
    scale = lcm(*(d+1 for d in degrees))
    return h**scale >= prod(clique_count(d+1,m)**(scale//(d+1)) for d in degrees)


def early_kill(m):
    for name, (n, es) in zip(test_names, tests):
        d = [sum(v in e for e in es) for v in range(n)]
        h = sum(all(m[colors[u]][colors[v]] for u,v in es)
                for colors in product(range(4),repeat=n))
        if not passes(d,h,m):
            return name, d, h
    return None


def p4_bound(d,l):
    scale=lcm(2,d+1,d+l+1)
    w=Fraction(2**l+1,3**l)
    return 3**(l*scale)*(1+(d+1)*w)**(scale//(d+1)) >= (
        7**(l*scale//2)*(2*(d+l)+3)**(scale//(d+l+1)))


orbits = {}
for bits in range(1024):
    m = [[0]*4 for _ in range(4)]
    for t,(i,j) in enumerate((i,j) for i in range(4) for j in range(i,4)):
        m[i][j]=m[j][i]=(bits>>t)&1
    orbits.setdefault(canon(m),m)
residual = {key for key,m in orbits.items() if positive_eigenvalues(m)>1
            and not early_kill(m)}
if residual != set(candidates) | set(refuted) | {join_key}:
    raise ValueError("explicit named orbits differ from residual")
af = {key for key,m in orbits.items() if positive_eigenvalues(m)<=1}
def mass(keys):
    return sum(len({tuple(orbits[key][p[i]][p[j]] for i in range(4) for j in range(i,4))
                    for p in permutations(range(4))}) for key in keys)
if (len(orbits), mass(af), mass(candidates), mass(refuted), mass({join_key})) != (90,136,159,66,24):
    raise ValueError("wrong independent category mass")
print("NAMED_ORBITS_PASS all=90, clique_minimizing=319, refuted=705 with exact explicit membership")

for label in ("11","12","14"):
    m=refute[label]
    h=clique_count(1,m,6)
    if passes([6]+[1]*6,h,m):
        raise ValueError(("star",label))
    print("STAR_WITNESS",label,h)
for label,k,b,expected in (("08",4,2,79461),("13",9,1,17155584)):
    m=refute[label]
    h=clique_count(k,m,b)
    if h!=expected or passes([k+b-1]*k+[1]*(k*b),h,m):
        raise ValueError(("corona",label,h))
    print("CORONA_WITNESS",label,h)

count = 0
for d in range(33):
    for l in range(1, 4):
        if d + l >= 2:
            if not p4_bound(d,l):
                raise ValueError((d,l))
            count += 1
if not 81**5 > 11*49**5 or not 9**17 > 69*7**17:
    raise ValueError("large-region integer bound failed")
print(f"P4_LOCAL_ALL_RANGES cutoff_d=33 cutoff_leaves=4 small_box={count} exact PASS")

for name in ("08","13"):
    m = refute[name]
    looped = [i for i in range(4) if m[i][i]]
    for b in (1,2):
        loop_cliques = [
            (len(s),sum(sum(m[v])**b for v in s),s)
            for k in range(1, len(looped)+1)
            for s in combinations(looped,k)
            if all(m[u][v] for u,v in combinations(s,2))
        ]
        omega = max(k for k, _, _ in loop_cliques)
        best = max(s for _,s,_ in loop_cliques)
        print("CORONA_CRITERION",name,b,omega,best,"strict",
              best**2 < omega**2 * sum(map(sum,m))**b)

if len(sys.argv) > 2:
    raise SystemExit("usage: verify_classification.py [output_csv]")

if len(sys.argv) == 2:
    def orbit_row(key, matrix):
        eigenvalues = positive_eigenvalues(matrix)
        if key in af:
            category, certificate, witness = "clique-minimizing", "antiferromagnetic", ""
        elif key == join_key:
            category, certificate, witness = "clique-minimizing", "weighted universal join", ""
        elif key in candidates:
            category, certificate, witness = "clique-minimizing", candidates[key], ""
        elif key in refuted:
            category, certificate = "not clique-minimizing", refuted[key]
            clique_size, leaves = {"08": (4, 2), "13": (9, 1)}.get(certificate, (1, 6))
            witness = (f"clique-{clique_size} with {leaves} leaves per vertex; "
                       f"hom={clique_count(clique_size,matrix,leaves)}")
        else:
            category, certificate = "not clique-minimizing", "small graph"
            name, _, value = early_kill(matrix)
            witness = f"{name}; hom={value}"
        return ["".join(map(str,key)),mass({key}),eigenvalues,category,certificate,witness]

    with open(sys.argv[1],"w",newline="",encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["canonical_bits","multiplicity","positive_eigenvalues",
                         "classification","certificate","witness"])
        writer.writerows(orbit_row(key, orbits[key]) for key in sorted(orbits))
