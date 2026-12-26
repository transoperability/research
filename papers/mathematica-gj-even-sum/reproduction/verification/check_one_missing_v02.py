"""Direct enumeration of the one-missing-coordinate equality branch."""
import sys
from pathlib import Path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from collections import Counter
import json

from check_projection_v01 import exact_components, partitions_by_pivot


def enumerate_boards(m):
    by_count = {
        k: [record for record in records if record[3] == 0]
        for k, records in partitions_by_pivot(m).items()
    }
    counters = Counter()
    samples = {}
    for np_used in range(1, m + 1):
        # With multiplicities in {1, 2}, the number of blocks fixes their sizes.
        if not by_count.get(np_used):
            continue
        p, pm, _, _, ps = by_count[np_used][0]
        pm = (*pm, 0)
        for nq in range(1, m + 1):
            nr = 2 * m + 1 - np_used - nq
            if not nq <= nr <= m:
                continue
            dims = (np_used + 1, nq, nr)
            a, b, c = sorted(dims)
            region = "strict" if 3 * a > b + c else "boundary_or_below"
            for q, qm, _, _, qs in by_count.get(nq, ()):
                for r, rm, _, _, rs in by_count.get(nr, ()):
                    triple_row = bool(ps & qs & rs)
                    lonely_row = bool(qs & rs)
                    shape = "three" if triple_row else "has_qr" if lonely_row else "no_qr"
                    counters[region, shape, "all"] += 1
                    replies = {x + y + z for x in pm for y in qm for z in rm}
                    if len(replies) != dims[0] * dims[1] * dims[2]:
                        continue
                    questions = tuple(zip(p, q, r))
                    assert exact_components(questions, dims) == (len(replies), None)
                    assert region != "strict", (dims, questions)
                    row_counts = tuple(
                        ((ps >> i) & 1) + ((qs >> i) & 1) + ((rs >> i) & 1)
                        for i in range(m)
                    )
                    assert min(row_counts) >= 1
                    assert sum(row_counts) == m + 2
                    counters[region, shape, "resolving"] += 1
                    samples.setdefault(shape, {
                        "dimensions_p_q_r": dims,
                        "questions": questions,
                        "singleton_counts": row_counts,
                    })
    return {
        "counts": {"/".join(key): value for key, value in sorted(counters.items())},
        "first_resolving_examples": samples,
    }


if __name__ == "__main__":
    print(json.dumps({m: enumerate_boards(m) for m in (5, 6, 7)}, indent=2))
