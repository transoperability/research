#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut
   Suboptimality on Simple Unweighted Graphs"

Reference framework:
  O. Gunluk and R. I. Oliveira, arXiv:2612.36995v1 (December 2026).

Properties:
  - Python standard library only; zero floating-point arithmetic; zero assert.
  - Builds the actual integer multigraphs G(n) for n in {15, 17, 21, 31, 51}.
  - Deterministic stdout and FNV-1a 64-bit digest.
  - Supports --negative (exits with status 2 on intentional perturbation).
"""

import sys
from fractions import Fraction as F

CERT_DATA = {15: {'K': 12, 'd': [1, 1, 1, 0, 0, -1, -1, -2, -1, -1, 0, 0, 1, 1, 1], 'seps': [[621, 16384], [325, 4096], [1399, 16384]], 'vecs': [[18, [-259707, -248678, -217425, -171166, -114297, -60726, -15720, 8636, 8636, -15720, -60726, -114297, -171166, -217425, -248678, -14954, -2644, 32452, 85120, 141853, 197531, 238847, 262144, 262144, 238847, 197531, 141853, 85120, 32452, -2644]], [18, [0, -105611, -193098, -247467, -262144, -232319, -159190, -59664, 59664, 159190, 232319, 262144, 247467, 193098, 105611, 0, -104961, -191680, -245064, -253192, -216870, -146218, -49408, 49408, 146218, 216870, 253192, 245064, 191680, 104961]], [18, [66752, 53143, 14924, -40561, -108044, -170828, -222727, -250175, -250175, -222727, -170828, -108044, -40561, 14924, 53143, 262144, 246932, 203948, 140658, 73013, 7084, -41334, -68251, -68251, -41334, 7084, 73013, 140658, 203948, 246932]]]}, 17: {'K': 15, 'd': [1, 1, 1, 0, 0, -1, -1, -1, 0, -1, -1, -1, 0, 0, 1, 1, 1], 'seps': [[507, 16384], [521, 8192], [1093, 16384]], 'vecs': [[18, [262144, 252671, 225506, 184255, 131853, 78423, 27746, -9908, -29998, -29998, -9908, 27746, 78423, 131853, 184255, 225506, 252671, 29928, 19717, -9662, -54600, -105708, -159133, -204370, -238029, -255563, -255563, -238029, -204370, -159133, -105708, -54600, -9662, 19717]], [18, [0, -92443, -172244, -228469, -256018, -248606, -205639, -134568, -44948, 44948, 134568, 205639, 248606, 256018, 228469, 172244, 92443, 0, -95491, -178282, -237388, -262144, -251929, -209656, -139396, -50663, 50663, 139396, 209656, 251929, 262144, 237388, 178282, 95491]], [18, [-57941, -47576, -17985, 26531, 83131, 141102, 196632, 238858, 262144, 262144, 238858, 196632, 141102, 83131, 26531, -17985, -47576, -259268, -248151, -216315, -168097, -113147, -55340, -5878, 31754, 51977, 51977, 31754, -5878, -55340, -113147, -168097, -216315, -248151]]]}, 21: {'K': 23, 'd': [2, 2, 2, 1, 1, 0, -1, -1, -2, -2, -4, -2, -2, -1, -1, 0, 1, 1, 2, 2, 2], 'seps': [[329, 16384], [171, 4096], [735, 16384]], 'vecs': [[18, [259661, 253665, 236195, 208761, 172633, 132336, 89744, 48725, 14663, -10806, -24026, -24026, -10806, 14663, 48725, 89744, 132336, 172633, 208761, 236195, 253665, 28220, 21550, 2057, -28754, -66654, -109961, -153097, -192272, -225740, -249375, -262144, -262144, -249375, -225740, -192272, -153097, -109961, -66654, -28754, 2057, 21550]], [18, [0, -76401, -146001, -202600, -243129, -262144, -258425, -231459, -184431, -119020, -43539, 43539, 119020, 184431, 231459, 258425, 262144, 243129, 202600, 146001, 76401, 0, -77277, -147726, -205124, -242217, -257759, -250054, -220608, -171156, -108290, -35403, 35403, 108290, 171156, 220608, 250054, 257759, 242217, 205124, 147726, 77277]], [18, [57474, 50665, 30913, 172, -40115, -84777, -131559, -176445, -213406, -240638, -254341, -254341, -240638, -213406, -176445, -131559, -84777, -40115, 172, 30913, 50665, 262144, 254587, 232596, 198150, 155914, 107818, 60200, 16979, -19788, -45507, -59121, -59121, -45507, -19788, 16979, 60200, 107818, 155914, 198150, 232596, 254587]]]}, 31: {'K': 49, 'd': [5, 5, 4, 4, 3, 2, 1, 0, -1, -2, -3, -3, -4, -5, -5, -2, -5, -5, -4, -3, -3, -2, -1, 0, 1, 2, 3, 4, 4, 5, 5], 'seps': [[155, 16384], [321, 16384], [43, 2048]], 'vecs': [[18, [262144, 259152, 250297, 235754, 216356, 192506, 165139, 135336, 104286, 73236, 43454, 16170, -6950, -25459, -38476, -45129, -45129, -38476, -25459, -6950, 16170, 43454, 73236, 104286, 135336, 165139, 192506, 216356, 235754, 250297, 259152, 44598, 41273, 31416, 15725, -5457, -30795, -59178, -89405, -120217, -150354, -178594, -203803, -225455, -242289, -253658, -259323, -259323, -253658, -242289, -225455, -203803, -178594, -150354, -120217, -89405, -59178, -30795, -5457, 15725, 31416, 41273]], [18, [0, -51116, -100083, -145726, -185269, -217758, -241729, -256057, -260001, -253235, -235859, -208393, -172466, -128691, -78668, -25440, 25440, 78668, 128691, 172466, 208393, 235859, 253235, 260001, 256057, 241729, 217758, 185269, 145726, 100083, 51116, 0, -54300, -106449, -153270, -193983, -226145, -248643, -260749, -262144, -252939, -233666, -205259, -168401, -125342, -77942, -27344, 27344, 77942, 125342, 168401, 205259, 233666, 252939, 262144, 260749, 248643, 226145, 193983, 153270, 106449, 54300]], [18, [45292, 42311, 33503, 19015, -318, -24068, -51331, -81045, -112032, -143052, -172852, -200226, -223448, -242039, -255219, -262144, -262144, -255219, -242039, -223448, -200226, -172852, -143052, -112032, -81045, -51331, -24068, -318, 19015, 33503, 42311, 260055, 256783, 247104, 231653, 210752, 185739, 157654, 127660, 96991, 66903, 38615, 13261, -8569, -25561, -37119, -43011, -43011, -37119, -25561, -8569, 13261, 38615, 66903, 96991, 127660, 157654, 185739, 210752, 231653, 247104, 256783]]]}, 51: {'K': 132, 'd': [13, 13, 13, 12, 11, 10, 9, 8, 7, 5, 4, 2, 0, -1, -3, -4, -6, -7, -9, -10, -11, -12, -12, -13, -13, -12, -13, -13, -12, -12, -11, -10, -9, -7, -6, -4, -3, -1, 0, 2, 4, 5, 7, 8, 9, 10, 11, 12, 13, 13, 13], 'seps': [[29, 8192], [15, 2048], [1, 128]], 'vecs': [[18, [262144, 261029, 257700, 252208, 244593, 234965, 223462, 210252, 195526, 179500, 162296, 144290, 125617, 106557, 87538, 68699, 50472, 32993, 16671, 1633, -11758, -23293, -32788, -40019, -44935, -47411, -47411, -44935, -40019, -32788, -23293, -11758, 1633, 16671, 32993, 50472, 68699, 87538, 106557, 125617, 144290, 162296, 179500, 195526, 210252, 223462, 234965, 244593, 252208, 257700, 261029, 47655, 46417, 42717, 36606, 28233, 17744, 5309, -8873, -24583, -41581, -59468, -78109, -97078, -116082, -134980, -153350, -171056, -187706, -203178, -217134, -229471, -240008, -248593, -255158, -259564, -261777, -261777, -259564, -255158, -248593, -240008, -229471, -217134, -203178, -187706, -171056, -153350, -134980, -116082, -97078, -78109, -59468, -41581, -24583, -8873, 5309, 17744, 28233, 36606, 42717, 46417]], [18, [0, -31486, -62485, -92516, -121317, -148437, -173448, -195953, -215595, -232058, -245182, -254645, -260343, -262144, -259975, -253818, -243780, -229897, -212451, -191528, -167572, -140920, -111948, -81317, -49222, -16397, 16397, 49222, 81317, 111948, 140920, 167572, 191528, 212451, 229897, 243780, 253818, 259975, 262144, 260343, 254645, 245182, 232058, 215595, 195953, 173448, 148437, 121317, 92516, 62485, 31486, 0, -33017, -65546, -97108, -126980, -154734, -179978, -202353, -221546, -237289, -249257, -257403, -261574, -261759, -257988, -250380, -239024, -224203, -206064, -185038, -161322, -135293, -107364, -77777, -47196, -15886, 15886, 47196, 77777, 107364, 135293, 161322, 185038, 206064, 224203, 239024, 250380, 257988, 261759, 261574, 257403, 249257, 237289, 221546, 202353, 179978, 154734, 126980, 97108, 65546, 33017]], [18, [42831, 41726, 38429, 32997, 25472, 15955, 4584, -8476, -23028, -38850, -55823, -73574, -91966, -110733, -129450, -147977, -165889, -183050, -199064, -213811, -226946, -238264, -247587, -254692, -259525, -261969, -261969, -259525, -254692, -247587, -238264, -226946, -213811, -199064, -183050, -165889, -147977, -129450, -110733, -91966, -73574, -55823, -38850, -23028, -8476, 4584, 15955, 25472, 32997, 38429, 41726, 262144, 260929, 257301, 251319, 243125, 232851, 220659, 206740, 191313, 174618, 157043, 138718, 120066, 101360, 82744, 64638, 47178, 30753, 15484, 1703, -10490, -20915, -29418, -35927, -40299, -42502, -42502, -40299, -35927, -29418, -20915, -10490, 1703, 15484, 30753, 47178, 64638, 82744, 101360, 120066, 138718, 157043, 174618, 191313, 206740, 220659, 232851, 243125, 251319, 257301, 260929]]]}}


def fnv1a_update(h, s):
    for ch in s:
        h ^= ord(ch)
        h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def emit(state, line):
    print(line)
    state[0] = fnv1a_update(state[0], line + "\n")


def fail(msg, code=1):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(code)


def build_laplacian(N, W):
    L = [[0] * N for _ in range(N)]
    deg = [0] * N
    for (a, b), w in W.items():
        L[a][b] -= w
        L[b][a] -= w
        deg[a] += w
        deg[b] += w
    for i in range(N):
        L[i][i] += deg[i]
    return L, deg


def count_below(L, deg, mu):
    """Exact number of generalized eigenvalues (L x = lam D x) strictly below mu via Sylvester inertia."""
    N = len(L)
    p, q = mu.numerator, mu.denominator
    A = [[F(q * L[i][j] - (p * deg[i] if i == j else 0)) for j in range(N)] for i in range(N)]
    neg = 0
    for k in range(N):
        piv = A[k][k]
        if piv == 0:
            return None
        if piv < 0:
            neg += 1
        rowk = A[k]
        for i in range(k + 1, N):
            f = A[i][k]
            if f == 0:
                continue
            f = f / piv
            Ai = A[i]
            for j in range(k + 1, N):
                if rowk[j] != 0:
                    Ai[j] -= f * rowk[j]
    return neg


def verify_barrier_lemma(h_state):
    # Verify exact equality on C_n x K_2 for n in {5, 7, 15} and K in {1, 3, 12}
    checked = 0
    for n in (5, 7, 15):
        for K in (1, 3, 12):
            N = 2 * n
            W = {}
            for j in range(n):
                u1, v1 = j, (j + 1) % n
                W[(u1, v1) if u1 < v1 else (v1, u1)] = K
                u2, v2 = n + j, n + (j + 1) % n
                W[(u2, v2) if u2 < v2 else (v2, u2)] = K
                W[(j, n + j)] = 1
            L, deg = build_laplacian(N, W)
            x = [1] * n + [-1] * n
            lam = F(2, 2 * K + 1)
            for i in range(N):
                lhs = F(sum(L[i][j] * x[j] for j in range(N)))
                if lhs != lam * deg[i] * x[i]:
                    fail("Barrier equality eigenvector check failed")
            bound = F(2, min(deg))
            if lam != bound:
                fail("Barrier equality bound mismatch")
            checked += 1
    emit(h_state, "CHECK1_BARRIER_EQUALITY cases=%d status=PASS" % checked)


def verify_instance(n, data, h_state, negative_mode=False):
    K = data["K"]
    d = data["d"]
    seps = [F(num, den) for num, den in data["seps"]]
    vecs = [v[1] for v in data["vecs"]]

    N = 2 * n
    W = {}
    def add(a, b, w):
        if a > b:
            a, b = b, a
        W[(a, b)] = W.get((a, b), 0) + w
    for j in range(n):
        add(j, (j + 1) % n, K + d[j])
        add(n + j, n + (j + 1) % n, K - d[j])
        add(j, n + j, 1)

    if negative_mode and n == 15:
        W[(0, 1)] += 1

    L, deg = build_laplacian(N, W)
    vol1 = sum(deg[:n])
    vol2 = sum(deg[n:])
    if vol1 != vol2:
        fail("Unequal cycle volumes at n=%d (%d vs %d)" % (n, vol1, vol2), code=2 if negative_mode else 1)

    dcross = [0] * N
    for (a, b), w in W.items():
        if (a < n) != (b < n):
            dcross[a] += w
            dcross[b] += w
    B = max(F(2 * dcross[u], deg[u]) for u in range(N))
    muB = B + B / 1000000

    # Exact Sylvester inertia counts: 1 below c0, 2 below s1, 3 below s2, 4 below muB
    c0, s1, s2 = seps
    counts = [count_below(L, deg, pt) for pt in (c0, s1, s2, muB)]
    if counts != [1, 2, 3, 4]:
        fail("Inertia count mismatch at n=%d: %s" % (n, counts))

    # Certify non-separation of cycles for each nontrivial eigenvector k = 1, 2, 3
    lows = [c0, s1, s2]
    highs = [s1, s2, muB]
    dmin = min(deg)
    for k in range(3):
        a, b = lows[k], highs[k]
        xs = vecs[k]
        Lx = [sum(L[i][j] * xs[j] for j in range(N) if L[i][j] != 0) for i in range(N)]
        nu2 = sum(deg[i] * xs[i] * xs[i] for i in range(N))
        lt = F(sum(xs[i] * Lx[i] for i in range(N)), nu2)
        if not (a < lt < b):
            fail("Rayleigh quotient outside bracket at n=%d k=%d" % (n, k + 1))
        gam = lt - a if (lt - a) < (b - lt) else (b - lt)
        r = [F(Lx[i]) - lt * deg[i] * xs[i] for i in range(N)]
        rho2 = sum(r[i] * r[i] / deg[i] for i in range(N))
        p1 = max(range(n), key=lambda i: xs[i])
        q2 = min(range(n, N), key=lambda i: xs[i])
        p2 = max(range(n, N), key=lambda i: xs[i])
        q1 = min(range(n), key=lambda i: xs[i])
        ok1 = (xs[p1] > xs[q2]) and ((xs[p1] - xs[q2]) ** 2) * gam * gam * dmin > 4 * rho2
        ok2 = (xs[p2] > xs[q1]) and ((xs[p2] - xs[q1]) ** 2) * gam * gam * dmin > 4 * rho2
        if not (ok1 and ok2):
            fail("Non-separation bound failed at n=%d k=%d" % (n, k + 1))

    wmin = min(min(K + t for t in d), min(K - t for t in d))
    m_edges = sum(W.values())
    N_sub = 2 * n + m_edges
    # Every non-cycle-separating threshold cut on the subdivided graph cuts >= 2*wmin edges
    # with smaller side volume <= 2*m_edges; comparison cut S0 has volume 4*n*K + n <= 2*m_edges
    # and cuts n edges, giving ratio >= (2*wmin/(2*m_edges)) / (n/(4*n*K + n)).
    vol_S0 = 4 * n * K + n
    if vol_S0 > 2 * m_edges:
        fail("Comparison cut side volume exceeds half total volume")
    bad_lb = F(2 * wmin, 2 * m_edges)
    opt_ub = F(n, vol_S0)
    ratio = bad_lb / opt_ub
    if not (ratio > 1):
        fail("Certified ratio not > 1 at n=%d" % n)
    emit(
        h_state,
        "CHECK2_CERT n=%d K=%d wmin=%d N_sub=%d B=%s ratio=%s status=PASS"
        % (n, K, wmin, N_sub, B, ratio),
    )


def verify_band_counterexample(h_state):
    b, r, s, mb = 16, 2, 2, 4
    N = 2 * mb * b
    adj = [set() for _ in range(N)]
    def vid(cyc, bag, i):
        return (cyc * mb + bag) * b + i
    for cyc in range(2):
        for bag in range(mb):
            for i in range(b):
                for j in range(i + 1, b):
                    if (j - i) % b not in (1, b - 1):
                        adj[vid(cyc, bag, i)].add(vid(cyc, bag, j))
                        adj[vid(cyc, bag, j)].add(vid(cyc, bag, i))
            nb = (bag + 1) % mb
            for i in range(b):
                for t in (0, 2):
                    u = vid(cyc, bag, i)
                    v = vid(cyc, nb, (i + t) % b)
                    if v in adj[u]:
                        fail("Unexpected multi-edge in counterexample")
                    adj[u].add(v)
                    adj[v].add(u)
    deg = [len(a) for a in adj]
    D = b - 1 - r + 2 * s
    if set(deg) != {D}:
        fail("Counterexample degree mismatch")
    x = [1 if (v % b) % 2 == 0 else -1 for v in range(N)]
    for bag in range(2 * mb):
        if sum(x[bag * b:(bag + 1) * b]) != 0:
            fail("Counterexample not zero-sum on bags")
    lam = F(12, 17)
    for u in range(N):
        Lx = deg[u] * x[u] - sum(x[v] for v in adj[u])
        if F(Lx) != lam * deg[u] * x[u]:
            fail("Counterexample eigen-equation failed")
    claimed = 1 - F(r, D)
    corrected = 1 - F(r + 2 * s, D)
    if not (corrected <= lam < F(3, 4) < claimed):
        fail("Counterexample ordering failed")
    emit(
        h_state,
        "CHECK3_BAND_COUNTEREXAMPLE b=%d r=%d s=%d D=%d lam=%s claimed=%s corrected=%s status=PASS"
        % (b, r, s, D, lam, claimed, corrected),
    )


def main():
    neg = len(sys.argv) >= 2 and sys.argv[1] == "--negative"
    h_state = [14695981039346656037]
    verify_barrier_lemma(h_state)
    for n in (15, 17, 21, 31, 51):
        verify_instance(n, CERT_DATA[n], h_state, negative_mode=neg)
    verify_band_counterexample(h_state)
    emit(h_state, "STATUS=PASS_ALL")
    print("TOTAL_FNV1A_64=%016x" % h_state[0])


if __name__ == "__main__":
    main()
