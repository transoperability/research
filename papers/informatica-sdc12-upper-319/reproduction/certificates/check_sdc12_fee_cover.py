"""Check the pin cover for the three fee pairs by Boolean case splitting."""
from collections import Counter
from functools import lru_cache
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

A, B = 1365, 2730
MASK = (1 << 12) - 1
TIGHTEST = "feeproof_rank_21_21_1365-0_2730-0_3402-1.json"
FEE_MODULES = {
    (20, 20): "FEE20_PAIR_CLOSED",
    (20, 21): "FEE2021_PAIR_CLOSED",
    (21, 21): "FEE2121_PAIR_CLOSED",
}


def reverse(word):
    return int(f"{word:012b}"[::-1], 2)


def deletion_set(word):
    return {(word & ((1 << bit) - 1)) | ((word >> (bit + 1)) << bit)
            for bit in range(12)}


def symbols(row):
    return tuple(sorted(row))


@lru_cache(maxsize=None)
def uncovered(cubes):
    if () in cubes:
        return None
    if not cubes:
        return {}
    word = Counter(w for cube in cubes for w, _ in cube).most_common(1)[0][0]
    for value in (0, 1):
        result = restrict(cubes, {word: value})
        if result is not None:
            return {word: value, **result}
    return None


def restrict(cubes, fixed):
    remaining = {
        tuple((word, value) for word, value in cube if word not in fixed)
        for cube in cubes
        if all(fixed.get(word, value) == value for word, value in cube)
    }
    return uncovered(tuple(sorted(remaining)))


def covered_pins(frontier, fees):
    cubes = set()
    masks = (0, MASK) if fees[0] == fees[1] else (0,)
    for _, pins in frontier:
        for m in masks:
            for flip in (False, True):
                cubes.add(symbols(((reverse(word) if flip else word) ^ m, value)
                                  for word, value in pins))
    return tuple(sorted(cubes))


def check():
    path = Path(__file__).resolve().parent / "VT320_UPPER_319_FULL.zip"
    if reverse(A) != B or A ^ MASK != B or not deletion_set(A) & deletion_set(B):
        raise SystemExit("Alternating-word symmetry incorrect")
    roots = ({A: 0, B: 0}, {A: 1, B: 0}, {A: 0, B: 1})
    with ZipFile(path) as outer:
        for fees, module in FEE_MODULES.items():
            frontier = []
            with ZipFile(BytesIO(outer.read(f"VT320_{module}.zip"))) as pack:
                for name in sorted(pack.namelist()):
                    if not name.endswith(".json") or name.startswith("vt320_"):
                        continue
                    leaf = json.loads(pack.read(name))
                    if (leaf.get("fees") != list(fees) or leaf.get("levels") != [7, 7]
                            or leaf.get("count_branch") != [[3, -1, -15], [9, -1, -15]]):
                        raise SystemExit(f"Incorrect fee or profile: {name}")
                    rows = leaf["pins"]
                    if len(rows) != len(dict(rows)) or any(v not in (0, 1) for _, v in rows):
                        raise SystemExit(f"Invalid pins: {name}")
                    frontier.append((name, rows))
            for root in roots:
                missing = restrict(covered_pins(frontier, fees), root)
                if missing is not None:
                    raise SystemExit(f"Uncovered fee {fees}: {root | missing}")
            print(f"FEE_PIN_COVER_PASS fees={fees} leaves={len(frontier)}")
            if fees == (21, 21):
                selected = [leaf for leaf in frontier if leaf[0] == TIGHTEST]
                if len(selected) != 1:
                    raise SystemExit("The tightest leaf is missing from the input")
                for rank, candidate in enumerate(frontier):
                    partial = frontier[:rank] + frontier[rank + 1:]
                    for root in roots:
                        missing = restrict(covered_pins(partial, fees), root)
                        if missing is not None:
                            break
                    if missing is not None:
                        print("MISSING_LEAF_CONTROL_PASS", candidate[0],
                              dict(sorted((root | missing).items())))
                        break
                else:
                    raise SystemExit("No single-leaf removal produced a gap")



if __name__ == "__main__":
    check()
