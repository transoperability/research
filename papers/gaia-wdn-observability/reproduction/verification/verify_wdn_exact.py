"""Independent EPANET incidence checks and exact Hanoi full-rank minimum."""

from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
INPUT_SHA256 = "0d46a70d4253cd1dbdb970007dc678a5dae1e8fd4208d831a5977fabfd62073d"


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def forest_parts(nodes, links):
    components = {node: {node} for node in nodes}
    for source, target in links:
        first, second = components[source], components[target]
        if first is second:
            return None
        first.update(second)
        for node in second:
            components[node] = first
    return components


def definite_finish(supports, sensors):
    white = set(supports) - sensors
    while True:
        forced = set()
        for row in supports.values():
            remaining = white & row
            if len(remaining) == 1:
                forced.update(remaining)
        if not forced:
            return white
        white.difference_update(forced)


def incidence_rows(nodes, links):
    adjacency = {("head", node): set() for node in nodes}
    for link, (source, target) in links.items():
        flow = ("flow", link)
        adjacency[flow] = {("head", source), ("head", target)}
        for endpoint in adjacency[flow]:
            adjacency[endpoint].add(flow)
    return adjacency


def zero_forces(adjacency, seeds):
    blue = set(seeds)
    pending = list(seeds)
    while pending:
        source = pending.pop()
        white = adjacency[source] - blue
        if len(white) == 1:
            target = white.pop()
            blue.add(target)
            pending.append(target)
            pending.extend(adjacency[target] & blue)
    return len(blue) == len(adjacency)


def verify_full_rank(nodes, links, adjacency):
    components = forest_parts(nodes, [pair for link, pair in links.items() if link not in {"3", "16", "25"}])
    require(components is not None and len(next(iter(components.values()))) == len(nodes),
            "Reference complement is not a spanning tree")
    witness = json.loads((ROOT / "witnesses/Hanoi_full_rank_witness.json").read_text())
    require(witness["input"] == "hanoi-3.inp", "Unexpected full-rank witness input")
    placement = {("flow", label) for label in witness["flow_ids"]}
    placement.update(("head", label) for label in witness["head_ids"])
    require(len(placement) == 5 and placement <= adjacency.keys(), "Invalid full-rank placement")
    require(zero_forces(adjacency, placement), "Five-sensor full-rank placement did not force")
    tree_count = 0
    checked = 0
    for flows in combinations(links, 3):
        components = forest_parts(nodes, [pair for link, pair in links.items() if link not in flows])
        if components is None:
            continue
        tree_count += 1
        seeds = {("flow", link) for link in flows}
        for node in nodes:
            checked += 1
            require(not zero_forces(adjacency, seeds | {("head", node)}),
                    f"Four sensors unexpectedly force: {flows}, head {node}")
    require(tree_count > 0 and checked == tree_count * len(nodes), "Incomplete enumeration")
    print(f"PASS: full rank 5, {tree_count} spanning-tree complements, {checked} four-sensor placements rejected")


def independently_parse(path):
    sections = {}
    section = ""
    for raw in path.read_text().splitlines():
        row = raw.split(";", 1)[0].split()
        if not row:
            continue
        if row[0].startswith("["):
            section = row[0].upper()
        else:
            sections.setdefault(section, []).append(row)
    heads = [row[0] for key in ("[JUNCTIONS]", "[RESERVOIRS]", "[TANKS]") for row in sections.get(key, [])]
    links = [row[:3] for key in ("[PIPES]", "[PUMPS]", "[VALVES]") for row in sections.get(key, [])]
    require(len(set(heads)) == len(heads), f"Duplicate head identifier in {path.name}")
    flows = {link: (u, v) for link, u, v in links}
    require(len(flows) == len(links), f"Duplicate flow identifier in {path.name}")
    require(all(u in heads and v in heads and u != v for u, v in flows.values()),
            f"Invalid or coincident endpoints in {path.name}")
    return heads, flows


def parse_wdn_v2(path):
    secs = {}
    cur = None
    for line in Path(path).read_text(errors="ignore").splitlines():
        s = line.strip()
        if not s or s.startswith(";"):
            continue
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
    n_nx = m + n
    nbrs_no_self = [set() for _ in range(n_nx)]
    for k, (_lid, u, v) in enumerate(links):
        iu, iv = jmap[u], jmap[v]
        nbrs_no_self[k].add(iu)
        nbrs_no_self[iu].add(k)
        nbrs_no_self[k].add(iv)
        nbrs_no_self[iv].add(k)
    nbrs_m = [sorted(nbrs_no_self[i] | ({i} if i < m else set())) for i in range(n_nx)]
    nbrs_mbar = [sorted(nbrs_no_self[i]) for i in range(n_nx)]
    return n_nx, m, n, nbrs_m, nbrs_mbar


def main():
    for label in ("Hanoi", "AnyTown", "Net3", "DTown", "LTown"):
        witness = json.loads((ROOT / f"witnesses/{label}_witness.json").read_text())
        path = ROOT / "inputs" / witness["inp"]
        heads, links = independently_parse(path)
        coordinates = [("flow", link) for link in links] + [("head", head) for head in heads]
        index = {coord: i for i, coord in enumerate(coordinates)}
        expected_mbar = incidence_rows(heads, links)
        expected_m = {coord: row | ({coord} if coord[0] == "flow" else set())
                      for coord, row in expected_mbar.items()}
        n, m, h, actual_m, actual_mbar = parse_wdn_v2(path)
        require((n, m, h) == (len(coordinates), len(links), len(heads)), f"Bad dimensions for {label}")
        measured = witness["sensors"]
        require(len(set(measured)) == len(measured) == witness["k"] and
                all(0 <= i < n for i in measured), f"Bad sensor indices for {label}")
        reached = {coordinates[0]}
        pending = [coordinates[0]]
        while pending:
            new = expected_mbar[pending.pop()] - reached
            reached.update(new)
            pending.extend(new)
        require(len(reached) == n and len(measured) == m - h + 2,
                f"Incorrect connected loopless budget for {label}")
        seeds = {coordinates[i] for i in measured}
        for expected, actual in ((expected_m, actual_m), (expected_mbar, actual_mbar)):
            reconstructed = [sorted(index[target] for target in expected[coord]) for coord in coordinates]
            require(reconstructed == actual, f"Support-array mismatch for {label}")
            white = definite_finish(expected, seeds)
            require(not white, f"Propagation left {len(white)} white states in {label}")
        print(f"SUPPORTS {label}: {n} rows per pattern, zero white states in both")
        if label == "Hanoi":
            require(sha256(path.read_bytes()).hexdigest() == INPUT_SHA256, "Unexpected Hanoi input SHA-256")
            verify_full_rank(heads, links, expected_mbar)


if __name__ == "__main__":
    main()
