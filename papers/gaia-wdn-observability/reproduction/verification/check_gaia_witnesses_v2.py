import json, pathlib
d = pathlib.Path(__file__).resolve().parent.parent

def parse_wdn(path):
    secs = {}
    cur = None
    for line in pathlib.Path(path).read_text(errors="ignore").splitlines():
        s = line.strip()
        if not s or s.startswith(";"): continue
        if s.startswith("[") and s.endswith("]"):
            cur = s.upper()
            secs.setdefault(cur, [])
        elif cur:
            secs[cur].append(s.split(";")[0].split())
    juncs = [r[0] for r in secs.get("[JUNCTIONS]", [])] + [r[0] for r in secs.get("[RESERVOIRS]", [])] + [r[0] for r in secs.get("[TANKS]", [])]
    links = []
    for sec in ("[PIPES]", "[PUMPS]", "[VALVES]"):
        for r in secs.get(sec, []):
            links.append((r[0], r[1], r[2]))
    m = len(links)
    n = len(juncs)
    jmap = {jid: m + idx for idx, jid in enumerate(juncs)}
    N_nx = m + n
    nbrs_no_self = [set() for _ in range(N_nx)]
    for k, (lid, u, v) in enumerate(links):
        iu, iv = jmap[u], jmap[v]
        nbrs_no_self[k].add(iu); nbrs_no_self[iu].add(k)
        nbrs_no_self[k].add(iv); nbrs_no_self[iv].add(k)
    nbrs_M = [sorted(nbrs_no_self[i] | ({i} if i < m else set())) for i in range(N_nx)]
    nbrs_Mbar = [sorted(nbrs_no_self[i]) for i in range(N_nx)]
    return N_nx, m, n, nbrs_M, nbrs_Mbar

def trace_alg1(sensors, N_nx, nbrs):
    black = [False] * N_nx
    for s in sensors:
        black[s] = True
    while True:
        prog = False
        for i in range(N_nx):
            w = [u for u in nbrs[i] if not black[u]]
            if len(w) == 1:
                black[w[0]] = True
                prog = True
        if not prog:
            break
    return all(black)

for label, wfn in [
    ("Hanoi", "witnesses/Hanoi_witness.json"),
    ("AnyTown", "witnesses/AnyTown_witness.json"),
    ("Net3", "witnesses/Net3_witness.json"),
    ("DTown", "witnesses/DTown_witness.json"),
    ("LTown", "witnesses/LTown_witness.json"),
]:
    w = json.loads((d / wfn).read_text())
    N, m, n, nbrs_M, nbrs_Mbar = parse_wdn(d / "inputs" / w["inp"])
    sens = w["sensors"]
    if not (len(sens) == len(set(sens)) == w["k"]):
        raise ValueError(f"Bad sensor count on {label}")
    ok1 = trace_alg1(sens, N, nbrs_M)
    ok2 = trace_alg1(sens, N, nbrs_Mbar)
    if not (ok1 and ok2):
        raise ValueError(f"Failed Alg1 on {label}")
    print(f"WITNESS_OK {label} k={len(sens)} N={N} M={ok1} Mbar={ok2}")
