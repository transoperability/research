"""Extract class maps from CTblLib ctoorth2.tbl and certify D4(2), D4(3), and twisted E6(2)."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys


def fusion(table, source, target):
    pattern = rf'ALF\("{re.escape(source)}","{re.escape(target)}",\[([\d,\s]+)\]'
    match = re.search(pattern, table)
    if match is None:
        raise ValueError(f"No stored map {source} -> {target}")
    return [int(x) for x in match[1].split(",")]


def fibers(mapping):
    result = defaultdict(list)
    for index, target in enumerate(mapping, 1):
        result[target].append(index)
    return list(result.values())


def compose_fusions(a, b):
    return [b[x - 1] for x in a]


def certify(table):
    inputs = {}
    summaries = {}
    for q, target, sub in [(2, "3.2", "2"), (3, "S4", "2_2")]:
        group = f"O8+({q})"
        to_r = fusion(table, group, group + ".3")
        to_t = fusion(table, group, group + "." + sub)
        r_to_full = fusion(table, group + ".3", group + "." + target)
        t_to_full = fusion(table, group + "." + sub, group + "." + target)
        total = compose_fusions(to_r, r_to_full)
        if total != compose_fusions(to_t, t_to_full):
            raise ValueError(f"Fusion routes disagree for q={q}")
        data = {"to_order_2": to_t, "to_order_3": to_r, "full": total}
        orbits = fibers(total)
        multiplicities = Counter(to_t)
        fixed = {i for i, v in enumerate(to_t, 1) if multiplicities[v] == 1}
        summary = {"orbit_sizes": dict(sorted(Counter(map(len, orbits)).items()))}
        if q == 2:
            action = small_s3_action("D4(2)", orbits, fibers(to_r), fibers(to_t), fixed)
            first, second = [b for b in orbits if len(b) == 3][:2]
            summary["witness"] = [next(x for x in first if x in fixed),
                                  next(x for x in second if x not in fixed)]
        else:
            to_c4 = fusion(table, group, group + ".4")
            data["to_order_4"] = to_c4
            c4_count = Counter(to_c4)
            # An orbit of size 6 has point stabilizer of order 4. A fixed point
            # for an involution plus no fixed points for any order-4 element
            # proves nonnormal Klein four here when the orbit has two t-fixes.
            usable = [b for b in orbits if len(b) == 6 and len(set(b) & fixed) == 2
                      and all(c4_count[to_c4[i - 1]] > 1 for i in b)]
            if len(usable) < 2 or any(len(b) == 24 for b in orbits):
                raise ValueError("D4(3) orbit certificate failed")
            summary["witness"] = [next(x for x in usable[0] if x in fixed),
                                  next(x for x in usable[1] if x not in fixed)]
            summary["witness_orbits"] = usable[:2]
            summary["involution_fixed_on_witness_orbits"] = [
                [x for x in b if x in fixed] for b in usable[:2]]
        summary["minimum"] = 2
        inputs[group] = data
        summaries[group] = summary
    return {"inputs": inputs, "result": summaries}, action


def twisted_e6_2(table):
    group = "2E6(2)"
    to_r = fusion(table, group, group + ".3")
    to_t = fusion(table, group, group + ".2")
    total = compose_fusions(to_r, fusion(table, group + ".3", group + ".3.2"))
    if total != compose_fusions(to_t, fusion(table, group + ".2", group + ".3.2")):
        raise ValueError("Fusion routes disagree for twisted E6(2)")
    multiplicities = Counter(to_t)
    fixed = {i for i, v in enumerate(to_t, 1) if multiplicities[v] == 1}
    action = small_s3_action(group, fibers(total), fibers(to_r), fibers(to_t), fixed)
    return {"to_order_2": to_t, "to_order_3": to_r, "full": total}, action


def small_s3_action(group, orbits, triality_blocks, involution_blocks, fixed):
    n = sum(map(len, orbits))
    triality_triples = {tuple(b) for b in triality_blocks if len(b) == 3}
    if any(len(b) not in {1, 2, 3} for b in orbits) or triality_triples != {
            tuple(b) for b in orbits if len(b) == 3}:
        raise ValueError("Expected only S3 orbits of size at most three")
    r = list(range(n))
    t = list(range(n))
    allowed = {frozenset(b) for b in involution_blocks}
    for b in orbits:
        if len(b) == 1:
            if b[0] not in fixed:
                raise ValueError("Involution moves a fixed point")
            continue
        if len(b) == 2:
            if frozenset(b) not in allowed:
                raise ValueError("Expected an involution swap on a two-orbit")
            a, c = b
            t[a - 1], t[c - 1] = c - 1, a - 1
            continue
        if len(set(b) & fixed) != 1:
            raise ValueError("Expected one involution fixed point per triple")
        f, = set(b) & fixed
        a, c = sorted(set(b) - fixed)
        if frozenset((a, c)) not in allowed:
            raise ValueError("Involution swaps points in different full orbits")
        r[f - 1], r[a - 1], r[c - 1] = a - 1, c - 1, f - 1
        t[a - 1], t[c - 1] = c - 1, a - 1
    if r[0] != 0 or t[0] != 0:
        raise ValueError("Identity class moved")
    return {"group": group, "expected_order": 6,
            "provenance": "actual extension fusion fibers, up to relabeling fixing t",
            "classes": [{"label": f"GAP:{i}"} for i in range(2, n + 1)],
            "generators": {"triality": [i - 1 for i in r[1:]],
                           "involution": [i - 1 for i in t[1:]]}}


if __name__ == "__main__":
    table_dir, output = map(Path, sys.argv[1:])
    results, action = certify((table_dir / "ctoorth2.tbl").read_text())
    e6_input, e6_action = twisted_e6_2((table_dir / "ctotwis2.tbl").read_text())
    output.mkdir(parents=True, exist_ok=True)
    for name, obj in {
        "d4_fusion_certificate": results, "d4_2_action": action,
        "twisted_e6_2_fusion_certificate": e6_input, "twisted_e6_2_action": e6_action,
    }.items():
        (output / f"{name}.json").write_text(json.dumps(obj, indent=2) + "\n")
