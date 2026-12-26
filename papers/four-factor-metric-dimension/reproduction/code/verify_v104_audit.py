"""Pure-integer dual-mode audit for v1.0.4: regime vs new lower bounds, 12 vs 102 scope, and (3,3,4,5) projections."""
import json
from itertools import combinations, product
from math import prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def resolves(dims, queries):
    seen = set()
    for secret in product(*(range(d) for d in dims)):
        vec = tuple(sum(1 for a, b in zip(q, secret) if a == b) for q in queries)
        if vec in seen:
            return False
        seen.add(vec)
    return len(seen) == prod(dims)


def main():
    rows = json.loads(ROOT.joinpath("data", "four_factor_witnesses.json").read_text())
    slices = json.loads(ROOT.joinpath("data", "three_factor_bounds.json").read_text())
    triple_val = {tuple(e["dims"]): e["value"] for e in slices}

    require(len(rows) == 114, "Expected 114 main cells")

    # 1. Regime partition (39/67/8) vs lower-bound provenance (106/1/7)
    r1 = r2 = r3 = 0
    regime3_cells = set()
    for row in rows:
        dims = tuple(row["dims"])
        f = row["value"]
        mu = max(triple_val[s] for s in combinations(dims, 3))
        require(mu == row["sub_max"], f"mu mismatch at {dims}")
        if f == dims[-1] - 1:
            r1 += 1
        elif f == mu:
            r2 += 1
        elif f == mu + 1:
            r3 += 1
            regime3_cells.add(dims)
        else:
            raise RuntimeError(f"Unexpected regime at {dims}")

    require((r1, r2, r3) == (39, 67, 8), f"Bad regime counts: {(r1, r2, r3)}")
    bailey_cell = (4, 4, 4, 4)
    require(bailey_cell in regime3_cells, "Bailey cell missing from regime 3")
    new_lb_cells = regime3_cells - {bailey_cell}
    require(len(new_lb_cells) == 7, f"Expected 7 new lower bounds, got {len(new_lb_cells)}")
    require(r1 + r2 == 106, "Expected 106 sub-product lower bounds")

    # 2. Verification scope: 12 retained CNF/DRAT certificates vs 102 archived execution logs
    retained = json.loads(ROOT.joinpath("drat", "retained.json").read_text())
    ret_cells = {tuple(map(int, r["case"].split("_m")[0].split("_"))) for r in retained}
    main_cells = {tuple(r["dims"]) for r in rows}
    require(len(ret_cells) == 12 and ret_cells <= main_cells, "Bad retained set")
    require(len(ret_cells & new_lb_cells) == 5, "Expected 5 new lower bounds in retained DRAT")

    arch_cells = set()
    for p in sorted(ROOT.joinpath("drat").glob("*_archived.jsonl")):
        for line in p.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                if "cell" in rec and rec.get("status") == "DRAT_VERIFIED":
                    arch_cells.add(tuple(rec["cell"]))
    log_only_cells = main_cells - ret_cells
    require(len(log_only_cells) == 102, f"Expected 102 log-only cells, got {len(log_only_cells)}")
    require(log_only_cells <= arch_cells, "Missing archived DRAT_VERIFIED logs for log-only cells")

    # 3. (3,3,4,5) projections: each 3-peg projection resolves in 5 questions; full 4-peg resolves in 6
    row_3345 = next(r for r in rows if tuple(r["dims"]) == (3, 3, 4, 5))
    require(row_3345["value"] == 6 and resolves((3, 3, 4, 5), row_3345["queries"]), "(3,3,4,5) 6-query witness failed")

    # Concrete 5-question resolving sets for each 3-peg projection: (3,4,5), (3,3,5), (3,3,4)
    proj_345 = [[0, 0, 0], [0, 1, 1], [1, 1, 2], [1, 2, 3], [1, 3, 3]]
    proj_335 = [[0, 0, 0], [1, 1, 1], [0, 0, 2], [2, 0, 3], [0, 2, 3]]
    proj_334 = [[0, 0, 0], [1, 0, 1], [1, 1, 2], [0, 0, 2], [2, 0, 1]]
    require(resolves((3, 4, 5), proj_345), "(3,4,5) 5-question projection failed")
    require(resolves((3, 3, 5), proj_335), "(3,3,5) 5-question projection failed")
    require(resolves((3, 3, 4), proj_334), "(3,3,4) 5-question projection failed")

    print("PASS_V104_AUDIT: regimes=39/67/8 new_lb=7 retained=12(5new+7replay) log_only=102 proj3345=5/5/5_full=6")


if __name__ == "__main__":
    main()
