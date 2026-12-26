"""Verify a scoped impossibility from candidate states. Standard Python 3.10+.

The exporter supplies candidate losing states and candidate symmetry classes.
Only records reachable in a proof from the explicitly supplied root are needed.
Tests, children, information bounds, and the action of every class generator are
re-derived here. A record proves only its exact (budget, sample bitset).
"""
import gzip
import itertools
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def indices(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def open_data(path):
    return gzip.open(path, "rt") if path.suffix == ".gz" else path.open()


def verify_file(certificate_path, d, n, k, ps):
    certificate = Path(certificate_path)
    samples = sorted(sum(1 << i for i in seq) for seq in itertools.combinations(range(n), d))
    columns = [sum(1 << j for j, s in enumerate(samples) if (s >> i) & 1) for i in range(n)]
    expected_root = sum(1 << i for i, s in enumerate(samples) if s & ((1 << ps) - 1))
    records = {}
    identities = {}
    root_id = None
    with open_data(certificate) as stream:
        header = stream.readline()
        fields = header.split()
        require(fields[0] == "HHW_STATES_POS", "unexpected format")
        parameters = dict(term.split("=", 1) for term in fields[1:])
        require([int(parameters[x]) for x in ("d", "n", "k", "pool")] == [d, n, k, ps], "wrong claim")
        for line in stream:
            fields = line.split()
            if fields[0] == "ROOT":
                require(root_id is None and len(fields) == 2, "duplicate or malformed root")
                root_id = int(fields[1])
                continue
            require(fields[0] == "S" and len(fields) == 5 and root_id is None, "bad state line")
            rid, depth, mask = int(fields[1]), int(fields[2]), int(fields[3], 16)
            require(0 < depth <= k and mask > 0 and mask.bit_length() <= len(samples), "state out of range")
            key = (depth, mask)
            require(key not in records and rid not in identities, "duplicate state or id")
            records[key] = (rid, fields[4])
            identities[rid] = key
    require(identities.get(root_id) == (k, expected_root), "wrong root")

    seen = set()
    test_count = 0

    def certify(depth, state):
        nonlocal test_count
        key = (depth, state)
        if key in seen:
            return
        require(key in records, "missing losing state")
        rid, raw_classes = records[key]
        count = state.bit_count()
        require(1 < count <= 1 << depth, f"unexpected state size at {rid}")
        classes = [list(map(int, c.split(","))) for c in raw_classes.split("|")]
        members = [samples[i] for i in indices(state)]
        support = set(members)
        free = {i for i, col in enumerate(columns) if 0 < (state & col) < state}
        require(sorted(i for c in classes for i in c) == sorted(free), f"bad partition at {rid}")
        choices = []
        for group in classes:
            for x, y in zip(group, group[1:]):
                pair = (1 << x) | (1 << y)
                xbit = 1 << x
                ybit = 1 << y
                for s in members:
                    sp = s & pair
                    if sp == xbit or sp == ybit:
                        if (s ^ pair) not in support:
                            raise ValueError(f"invalid symmetry at record {rid}")
            prefixes = [0]
            for item in group:
                prefixes.append(prefixes[-1] | (state & columns[item]))
            choices.append(prefixes)
        half = 1 << (depth - 1)
        outcomes = {0}
        for prefixes in choices:
            outcomes = {prior | extra for prior in outcomes for extra in prefixes}
        next_depth = depth - 1
        for pos in outcomes:
            neg = state ^ pos
            if not pos or not neg or pos.bit_count() > half or neg.bit_count() > half:
                continue
            if pos.bit_count() >= neg.bit_count():
                first, second = pos, neg
            else:
                first, second = neg, pos
            if (next_depth, first) in records:
                certify(next_depth, first)
            elif (next_depth, second) in records:
                certify(next_depth, second)
            else:
                raise ValueError(f"test has no refuted outcome at state {rid}")
        test_count += len(outcomes)
        seen.add(key)

    certify(k, expected_root)
    print(
        f"VERIFIED d={d} n={n} positive_pool={ps} root_samples={expected_root.bit_count()} "
        f"impossible_within={k} reachable_states={len(seen)} distinct_outcomes_checked={test_count} "
        f"input_states={len(records)}",
        flush=True,
    )


def main():
    base = Path(__file__).resolve().parent
    verify_file(base / "prior_5_15_full.states.gz", 5, 15, 13, 15)
    verify_file(base / "positive3_5_17.states.gz", 5, 17, 13, 3)


if __name__ == "__main__":
    main()
