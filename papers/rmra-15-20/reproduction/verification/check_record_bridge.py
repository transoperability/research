"""Join the RMRA refutations to the base encoder and rational survival masks."""
import hashlib
import itertools
import json
import sys
from pathlib import Path

from pysat.card import CardEnc, EncType

ROOTS = {73: (2, 65), 74: (1, 33), 75: (3, 100), 76: (1, 34),
         77: (1, 34), 78: (1, 35), 79: (1, 35), 80: (1, 36),
         81: (1, 36), 82: (1, 36)}
MASKS = tuple(range(3, 512, 4))


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def base_hash(n, aperture, units_count):
    per_lag = {}
    clauses = []
    variable = aperture + 1
    for lag in range(1, aperture + 1):
        pairs = []
        for left in range(aperture - lag + 1):
            right = left + lag
            variable += 1
            pairs.append((left, right, variable))
            clauses.extend(((-variable, left + 1), (-variable, right + 1)))
        per_lag[lag] = pairs
    clauses.extend(((1,), (aperture + 1,)))
    for lag, pairs in per_lag.items():
        clauses.append(tuple(aux for _, _, aux in pairs))
        if lag < aperture:
            for removed in range(1, aperture):
                avoiding = tuple(aux for left, right, aux in pairs if removed not in (left, right))
                clauses.append((-(removed + 1), *avoiding))
    card = CardEnc.atmost(lits=list(range(1, aperture + 2)), bound=n,
                          top_id=variable, encoding=EncType.seqcounter)
    clauses.extend(card.clauses)
    header = f"p cnf {card.nv} {len(clauses) + units_count}\n"
    body = "".join(" ".join(map(str, row)) + " 0\n" for row in clauses)
    return hashlib.sha256((header + body).encode())


def digest(base, units):
    trial = base.copy()
    trial.update("".join(f"{u} 0\n" for u in units).encode())
    return trial.hexdigest()


def literal(position, selected):
    return (position + 1) * (1 if selected else -1)


def manifest(path, id_count):
    result = {}
    with path.open() as stream:
        for line in stream:
            if line.startswith("#") or not line.strip():
                continue
            fields = line.split()
            key = tuple(fields[:id_count])
            require(key not in result, f"duplicate manifest entry {key}")
            result[key] = fields[id_count:id_count + 3]
    return result


def compare_n19(root):
    expected = manifest(root / "certificates/N19_DRAT_MANIFEST.tsv", 1)
    replay = {}
    with (root / "raw/replay19.log").open() as stream:
        for line in stream:
            fields = line.split()
            if len(fields) < 4 or not fields[0].startswith("L"):
                continue
            name, verification, cnf, core = fields[:4]
            require(name not in replay, name)
            replay[name] = (verification, cnf, core)
    count = 0
    for aperture in range(67, 87):
        base = base_hash(19, aperture, 8)
        positions = (2, 3, 4, aperture - 2, aperture - 3, aperture - 4)
        bits = tuple(x for x in itertools.product((0, 1), repeat=6) if x[:3] <= x[3:])
        for index, word in enumerate(bits, 1):
            name = f"L{aperture}_cube_{index:02d}_" + "".join(map(str, word))
            units = [2, aperture] + [literal(p, b) for p, b in zip(positions, word)]
            value = digest(base, units)
            cnf, core, _ = expected.pop((name,))
            require(value == cnf and replay.pop(name) == ("verified=1", cnf, core), name)
            count += 1
    require(not expected and not replay and count == 720, ("N19 coverage", count))
    return count


def pyth_surviving_masks(aperture):
    p, q = ROOTS[aperture]
    a, b, d = q*q - p*p, 2*p*q, q*q + p*p
    real, imag = 1, 0
    cosines = [d**aperture]
    for lag in range(1, aperture + 1):
        real, imag = (real*a - imag*b, imag*a + real*b)
        cosines.append(real*d**(aperture - lag))
    denominator = cosines[0]
    budget = 191 - 2*aperture
    upper = (400 - 4*aperture + 2)*denominator + 4*sum(cosines[1:-1]) + 2*cosines[-1]
    windows = {m: tuple(i for i in range(9) if (m >> i) & 1) for m in MASKS}
    for left, right in itertools.combinations_with_replacement(MASKS, 2):
        ixs, jxs = windows[left], windows[right]
        if any(sum(i + j == offset for i in ixs for j in jxs) < 2
               for offset in range(1, 9)):
            continue
        sensors = ixs + tuple(aperture - j for j in reversed(jxs))
        multiplicities = [0]*(aperture + 1)
        for x, y in itertools.combinations(sensors, 2):
            multiplicities[y-x] += 1
        excess = [max(0, number - 2) for number in multiplicities[:-1]]
        if sum(excess) <= budget and upper >= 2*sum(
                value*(denominator - cosines[lag]) for lag, value in enumerate(excess)):
            yield left, right


def compare_n20(root):
    expected = manifest(root / "certificates/N20_DRAT_MANIFEST.tsv", 2)
    bases = {aperture: base_hash(20, aperture, 18) for aperture in ROOTS}
    certified = {aperture: set() for aperture in ROOTS}
    matching = set()
    masks_by_key = {}
    with (root / "raw/cert20_log.jsonl").open() as stream:
        for line in stream:
            if not line.strip():
                continue
            row = json.loads(line)
            aperture, index = row["L"], row["cube"]
            key = (str(aperture), str(index))
            left, right = row["a"], row["b"]
            require((row["N"], row["rc"], row["verified"]) == (20, 20, 1), key)
            units = [literal(i, (left >> i) & 1) for i in range(9)]
            units += [literal(aperture-j, (right >> j) & 1) for j in range(9)]
            actual = digest(bases[aperture], units)
            cnf, core, size = expected[key]
            require(actual == row["cnf_sha256"] == cnf, key)
            require(masks_by_key.setdefault(key, (left, right)) == (left, right), key)
            if (row["core_xz_sha256"], str(row["core_xz_bytes"])) == (core, size):
                matching.add(key)
                certified[aperture].add((left, right))
    count = sum(map(len, certified.values()))
    require(matching == set(expected) and count == len(expected) == 12436, ("N20 manifest", count))
    survivor_count = 0
    for aperture in ROOTS:
        survivors = set(pyth_surviving_masks(aperture))
        require(survivors <= certified[aperture], (aperture, survivors - certified[aperture]))
        survivor_count += len(survivors)
        print(f"N20 L={aperture} pyth={len(survivors)} certified={len(certified[aperture])}")
    require(survivor_count == 12173, ("Pythagorean coverage", survivor_count))
    return count, survivor_count


def compare_tail():
    from math import comb
    for aperture in range(83, 96):
        q = 35 if aperture == 83 else 34 if aperture <= 85 else 33 if aperture <= 90 else 32
        norm, initial = q*q + 1, q*q - 1
        real = [1, initial]
        for _ in range(2, aperture + 1):
            real.append(2*initial*real[-1] - norm*norm*real[-2])
        denominator = norm**aperture
        upper = (400 - 4*aperture + 2)*denominator
        upper += 4*sum(real[k]*norm**(aperture-k) for k in range(1, aperture)) + 2*real[-1]
        require(upper < 0, ("tail", aperture, q))
    for n, last in ((19, 86), (20, 95)):
        require(2*last - 1 <= comb(n, 2) < 2*(last + 1) - 1, ("pair bound", n, last))
    return 13


if __name__ == "__main__":
    package = Path(sys.argv[1])
    check19 = compare_n19(package / "n19")
    check20, survivors = compare_n20(package / "n20")
    tail_count = compare_tail()
    print(f"RMRA_C2_RECORD_BRIDGE_PASS n19={check19} n20={check20} survivors={survivors} fourier_cnf=0 tail={tail_count}")

