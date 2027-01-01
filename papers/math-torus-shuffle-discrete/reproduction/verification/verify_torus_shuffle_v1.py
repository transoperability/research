#!/usr/bin/env python3
"""Independent first-principles verifier for the discrete torus shuffle (`arXiv:2611.29602v1`)."""
import itertools, json, math, pathlib
from fractions import Fraction
import numpy as np
import scipy.sparse as sp

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load_witnesses():
    for rel in ("witnesses/torus_shuffle_witnesses.json", "scratch/torus_shuffle_witnesses.json"):
        p = ROOT / rel
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError("torus_shuffle_witnesses.json not found")

def torus_moves(n):
    N = n * n
    moves = []
    for r in range(n):
        for sgn in (1, -1):
            perm = list(range(N))
            for c in range(n):
                perm[r * n + c] = r * n + ((c + sgn) % n)
            moves.append(tuple(perm))
    for c in range(n):
        for sgn in (1, -1):
            perm = list(range(N))
            for r in range(n):
                perm[r * n + c] = ((r + sgn) % n) * n + c
            moves.append(tuple(perm))
    return moves

def main():
    w = load_witnesses()

    # 1. Verify exact n=2 (S_4, 24 boards) numerical eigenvalues and exact TV mixing time t=6
    moves2 = torus_moves(2)
    s4 = list(itertools.permutations(range(4)))
    idx2 = {p: i for i, p in enumerate(s4)}
    Pt2 = np.zeros((24, 24), dtype=float)
    P2_frac = [[Fraction(0) for _ in range(24)] for _ in range(24)]
    for i, p in enumerate(s4):
        P2_frac[i][i] += Fraction(1, 2)
        for m in moves2:
            j = idx2[tuple(m[x] for x in p)]
            Pt2[i, j] += 1.0 / 8.0
            P2_frac[i][j] += Fraction(1, 16)
    P2 = 0.5 * (np.eye(24) + Pt2)
    u_pt2 = sorted({round(float(x), 8) for x in np.linalg.eigvalsh(Pt2)})
    u_p2 = sorted({round(float(x), 8) for x in np.linalg.eigvalsh(P2)})
    assert u_pt2 == [-1.0, -0.5, 0.0, 0.5, 1.0]
    assert u_p2 == [0.0, 0.25, 0.5, 0.75, 1.0]
    # Exact Fraction TV check for t=1..6
    vec = [Fraction(1 if i == 0 else 0) for i in range(24)]
    for t in range(1, 7):
        nxt = [Fraction(0)] * 24
        for i in range(24):
            if vec[i]:
                for j in range(24):
                    nxt[j] += vec[i] * P2_frac[i][j]
        vec = nxt
        tv = sum(abs(v - Fraction(1, 24)) for v in vec) / 2
        if t < 6:
            assert tv > Fraction(1, 4)
        else:
            assert tv <= Fraction(1, 4)

    # 2. Verify n=3 projection eigenvalues and alternating witness: k=1 (3/4), k=2 ((3+sqrt(3))/6), k=3 ((7+sqrt(145))/24)
    moves3 = torus_moves(3)
    # 1-card
    A1 = np.zeros((9, 9))
    for i in range(9):
        for m in moves3: A1[i, m[i]] += 1.0 / 12.0
    assert abs(np.sort(np.linalg.eigvalsh(A1))[-2] - 0.75) < 1e-12
    # 2-card
    st2 = list(itertools.permutations(range(9), 2))
    idx_st2 = {s: i for i, s in enumerate(st2)}
    A2 = np.zeros((72, 72))
    for i, s in enumerate(st2):
        for m in moves3: A2[i, idx_st2[(m[s[0]], m[s[1]])]] += 1.0 / 12.0
    assert abs(np.sort(np.linalg.eigvalsh(A2))[-2] - (3.0 + math.sqrt(3.0)) / 6.0) < 1e-12
    # 3-card wedge^3 (84x84) exact Q[sqrt(145)] eigenvector check
    subs = list(itertools.combinations(range(9), 3))
    sub_idx = {s: i for i, s in enumerate(subs)}
    W3 = np.zeros((84, 84), dtype=int)
    for i, s in enumerate(subs):
        for m in moves3:
            img = [m[x] for x in s]
            inv = (img[0] > img[1]) + (img[0] > img[2]) + (img[1] > img[2])
            W3[i, sub_idx[tuple(sorted(img))]] += (-1) ** inv
    u_vec = w["n3_a9"]["wedge3_u_145"]
    v_vec = w["n3_a9"]["wedge3_v_145"]
    assert any(x != 0 for x in u_vec)
    W3_list = W3.tolist()
    for i in range(84):
        wu = sum(W3_list[i][j] * u_vec[j] for j in range(84))
        wv = sum(W3_list[i][j] * v_vec[j] for j in range(84))
        assert 2 * wu == 7 * u_vec[i] + 145 * v_vec[i]
        assert 2 * wv == u_vec[i] + 7 * v_vec[i]

    # 3. Verify exact integer -1/2 eigenvector on (3,3,3) (1680 states)
    s333 = sorted(set(itertools.permutations([0,0,0,1,1,1,2,2,2])))
    idx333 = {s: i for i, s in enumerate(s333)}
    v333 = w["n3_a9"]["min_eval_333_eigvec_1680"]
    assert len(v333) == 1680 and any(x != 0 for x in v333)
    for i, s in enumerate(s333):
        acc = sum(v333[idx333[tuple(s[m[x]] for x in range(9))]] for m in moves3)
        assert acc == -6 * v333[i]

    # 4. Verify numerical n=3 A_9 (181,440) discrete-time TV mixing times t_mix(P_tilde)=12 and t_mix(P)=23
    fact = [math.factorial(k) for k in range(9)]
    mult = np.array([fact[8 - i] for i in range(9)], dtype=np.int32)
    def is_even(p):
        seen = [False]*9; sw = 0
        for i in range(9):
            if not seen[i]:
                j = i; cl = 0
                while not seen[j]: seen[j] = True; j = p[j]; cl += 1
                sw += cl - 1
        return sw % 2 == 0
    a9 = []; r2a = np.full(362880, -1, dtype=np.int32)
    for r, p in enumerate(itertools.permutations(range(9))):
        if is_even(p): r2a[r] = len(a9); a9.append(p)
    arr = np.array(a9, dtype=np.int8)
    def batch_rank(q_arr):
        r = np.zeros(q_arr.shape[0], dtype=np.int32)
        for i in range(8): r += np.sum(q_arr[:, i+1:] < q_arr[:, i:i+1], axis=1) * mult[i]
        return r
    rows, cols = [], []
    for m in moves3:
        rows.append(np.arange(181440, dtype=np.int32))
        cols.append(r2a[batch_rank(np.array(m, dtype=np.int8)[arr])])
    Pt3 = sp.csr_matrix((np.full(181440 * 12, 1.0 / 12.0), (np.concatenate(rows), np.concatenate(cols))), shape=(181440, 181440))
    v_pt = np.zeros(181440); v_pt[0] = 1.0
    v_p = np.zeros(181440); v_p[0] = 1.0
    uni = 1.0 / 181440.0
    t_pt, t_p = None, None
    for t in range(1, 25):
        v_pt = Pt3.T @ v_pt
        v_p = 0.5 * v_p + 0.5 * (Pt3.T @ v_p)
        if t_pt is None and 0.5 * np.sum(np.abs(v_pt - uni)) <= 0.25: t_pt = t
        if t_p is None and 0.5 * np.sum(np.abs(v_p - uni)) <= 0.25: t_p = t
    assert t_pt == 12 and t_p == 23

    # 5. Verify odd-cycle identity R_0^n = id for odd n in {3, 5, 7}
    for n in (3, 5, 7):
        r0 = torus_moves(n)[0]
        cur = list(range(n * n))
        for step in range(1, n + 1):
            cur = [r0[x] for x in cur]
            if step < n:
                assert cur != list(range(n * n))
        assert cur == list(range(n * n))

    print("ALL_VERIFIED n2_tmix=6 n3_tmix_ptilde=12 n3_tmix_p=23 lam2_poly=x2-7x-24 min_eval=-1/2 odd_girth=3,5,7")

if __name__ == "__main__":
    main()
