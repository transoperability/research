import itertools, json, subprocess, time, os

KISSAT = os.path.expanduser('kissat')
DRAT_TRIM = os.path.expanduser('drat-trim')
CERT_DIR = 'certificates'
WIT_DIR = 'witnesses'

pts4 = list(itertools.product((0,1,2), repeat=4))
idx4 = {p: i for i, p in enumerate(pts4)}
pts5 = list(itertools.product((0,1,2), repeat=5))
idx5 = {p: i for i, p in enumerate(pts5)}

def sinz_atleast(vars_list, k, clauses, nv):
    n = len(vars_list)
    neg = [-v for v in vars_list]
    m = n - k
    if m <= 0:
        if k > n: clauses.append([1]); clauses.append([-1])
        return nv
    if m >= n: return nv
    s = [[nv + i*m + j for j in range(k if False else m)] for i in range(n-1)]
    nv += (n-1)*m
    clauses.append([-neg[0], s[0][0]])
    for j in range(1, m): clauses.append([-s[0][j]])
    for i in range(1, n-1):
        clauses.append([-neg[i], s[i][0]])
        clauses.append([-s[i-1][0], s[i][0]])
        for j in range(1, m):
            clauses.append([-neg[i], -s[i-1][j-1], s[i][j]])
            clauses.append([-s[i-1][j], s[i][j]])
        clauses.append([-neg[i], -s[i-1][m-1]])
    clauses.append([-neg[n-1], -s[n-2][m-1]])
    return nv

# 1. POSCTRL witnesses
H4 = [list(p) for p in pts4 if (p[0]+p[1]+p[2])%3==0 and (p[1]+2*p[2]+p[3])%3==0]
K1_4 = [[b] + h for b in (0, 1) for h in H4]
K0_5 = [[a] + h for a in (0, 1, 2) for h in H4]
K1_5_54 = [[b, a] + h for b in (0, 1) for a in (0, 1, 2) for h in H4]

# Kolev Proposition 2 non-appended-Hamming K(2,4)=36 code:
A = [[0,0,0],[1,1,1],[2,2,2]]
B = [[0,1,2],[1,2,0],[2,0,1]]
C = [[0,2,1],[2,1,0],[1,0,2]]
tbl = {
    (0,0,0): A, (0,0,1): B, (0,0,2): B,
    (0,1,0): C, (0,1,1): C, (0,1,2): A,
    (1,0,0): B, (1,0,1): A, (1,0,2): C,
    (1,1,0): B, (1,1,1): A, (1,1,2): B,
}
K2_4_nonham = [[b0, b1, t0] + vec for (b0, b1, t0), block in tbl.items() for vec in block]

# 2. Explicit A_3(5,3)=18 ternary code witness via kissat SAT
cl_18 = [[1]]
for i in range(243):
    for j in range(i+1, 243):
        if sum(pts5[i][c] != pts5[j][c] for c in range(5)) <= 2:
            cl_18.append([-(i+1), -(j+1)])
nv = 244
nv = sinz_atleast(list(range(1, 244)), 18, cl_18, nv)
cnf18 = 'scratch/kolev_run/a3_5_3_18.cnf'
with open(cnf18, 'w') as f:
    f.write(f'p cnf {nv-1} {len(cl_18)}\n')
    for cl in cl_18: f.write(' '.join(map(str, cl)) + ' 0\n')
t0 = time.time()
p18 = subprocess.run([KISSAT, '--plain', '--time=10', cnf18], capture_output=True, text=True)
dt18 = time.time() - t0
print('A3(5,3)>=18:', [l for l in p18.stdout.splitlines() if l.startswith('s ')], f'{dt18:.2f}s')
A3_18_code = []
for line in p18.stdout.splitlines():
    if line.startswith('v '):
        for tok in line.split()[1:]:
            val = int(tok)
            if 1 <= val <= 243:
                A3_18_code.append(list(pts5[val-1]))
assert len(A3_18_code) == 18

# 3. A_3(5,3) >= 19 UNSAT + DRAT + drat-trim
cl_19 = [[1]]
for i in range(243):
    for j in range(i+1, 243):
        if sum(pts5[i][c] != pts5[j][c] for c in range(5)) <= 2:
            cl_19.append([-(i+1), -(j+1)])
nv19 = 244
nv19 = sinz_atleast(list(range(1, 244)), 19, cl_19, nv19)
cnf19 = f'{CERT_DIR}/a3_5_3_19.cnf'
drat19 = f'{CERT_DIR}/a3_5_3_19.drat'
with open(cnf19, 'w') as f:
    f.write(f'p cnf {nv19-1} {len(cl_19)}\n')
    for cl in cl_19: f.write(' '.join(map(str, cl)) + ' 0\n')
t0 = time.time()
p19 = subprocess.run([KISSAT, '--plain', '--time=15', cnf19, drat19], capture_output=True, text=True)
dt19 = time.time() - t0
print('A3(5,3)>=19:', [l for l in p19.stdout.splitlines() if l.startswith('s ')], f'{dt19:.2f}s')
t0 = time.time()
dt_out = subprocess.run([DRAT_TRIM, cnf19, drat19], capture_output=True, text=True)
dt_time = time.time() - t0
print('drat-trim rc=', dt_out.returncode, f'{dt_time:.2f}s', [l for l in dt_out.stdout.splitlines() if 'VERIFIED' in l or 'lemmas' in l])

# 4. Also check K(1,5) splits (21, 24) and (22, 23) briefly (5s cap each) for honest boundary reporting
balls5 = [[idx5[p]] + [idx5[tuple((p[k]+v)%3 if k==c else p[k] for k in range(5))] for c in range(5) for v in (1,2)] for p in pts5]
split_results = {}
for c0, c1 in [(20, 25), (21, 24), (22, 23)]:
    cl = [[1]] # fix 00000 in C0
    for p in range(243):
        cl.append([q+1 for q in balls5[p]] + [243 + p + 1])
        cl.append([243 + q + 1 for q in balls5[p]] + [p + 1])
    nv_s = 487
    nv_s = sinz_atleast([-i for i in range(1, 244)], 243 - c0, cl, nv_s)
    nv_s = sinz_atleast([-i for i in range(244, 487)], 243 - c1, cl, nv_s)
    cnf_s = f'scratch/kolev_run/k15_{c0}_{c1}.cnf'
    with open(cnf_s, 'w') as f:
        f.write(f'p cnf {nv_s-1} {len(cl)}\n')
        for x in cl: f.write(' '.join(map(str, x)) + ' 0\n')
    t0 = time.time()
    ps = subprocess.run([KISSAT, '--plain', '--time=5', cnf_s], capture_output=True, text=True)
    st = [l for l in ps.stdout.splitlines() if l.startswith('s ')]
    split_results[f'{c0}_{c1}'] = {'status': st[0] if st else 's UNKNOWN', 'time_s': round(time.time()-t0, 2), 'vars': nv_s-1, 'clauses': len(cl)}
    print(f'Split ({c0},{c1}):', split_results[f'{c0}_{c1}'])

# Save complete structured JSON witnesses
out = {
    'posctrl': {
        'K_0_4_hamming': H4,
        'K_1_4_appended': K1_4,
        'K_2_4_kolev_prop2_non_hamming': K2_4_nonham,
        'K_0_5_appended': K0_5,
        'K_1_5_ub54': K1_5_54,
    },
    'a3_5_3_exact_18': {
        'witness_size18': A3_18_code,
        'sat_time_s': round(dt18, 3),
        'unsat19_vars': nv19 - 1,
        'unsat19_clauses': len(cl_19),
        'unsat19_kissat_s': round(dt19, 3),
        'drat_trim_s': round(dt_time, 3),
        'drat_trim_tail': [l for l in dt_out.stdout.splitlines() if l.strip()][-5:],
    },
    'k15_45_splits_probe_5s': split_results,
}
with open(f'{WIT_DIR}/mixed_covering_witnesses.json', 'w') as f:
    json.dump(out, f, indent=2)
print('Wrote witnesses JSON OK')
