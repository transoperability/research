"""Check integer ray arithmetic and binary branch coverage on fixed OPBs."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

from check_refined5_farkas import read_rows


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key}")
        result[key] = value
    return result


def read_json(path):
    raw = path.read_bytes()
    print(f"sha256 {sha256(raw).hexdigest()} {path.name}")
    return json.loads(raw, object_pairs_hook=unique_object)


def ray(n, rows, multipliers):
    require(bool(multipliers), "empty ray")
    columns = [0] * n
    rhs_sum = 0
    seen = set()
    for index, weight in multipliers:
        require(type(index) is int and 0 <= index < len(rows) and index not in seen,
                f"invalid row {index}")
        require(type(weight) is int and weight != 0, f"invalid multiplier {weight}")
        seen.add(index)
        terms, sign, rhs = rows[index]
        require(sign == "=" or (sign == ">=" and weight > 0) or (sign == "<=" and weight < 0),
                f"wrong sign at row {index}")
        for variable, coefficient in terms:
            columns[variable] += weight * coefficient
        rhs_sum += weight * rhs
    return columns, rhs_sum


def normalize_cube(raw, n):
    cube = {}
    for label, value in raw.items():
        index = int(label)
        require(str(index) == label and 0 <= index < n, f"invalid zero-based column {label}")
        require(type(value) is int and value in (0, 1), f"invalid branch value {value}")
        cube[index] = value
    return cube


def box_max(columns, cube):
    free_max = sum(max(0, a) for a in columns)
    return free_max + sum(columns[i] * v - max(0, columns[i]) for i, v in cube.items())


def partition(cubes, split):
    histogram = Counter()
    for values in product((0, 1), repeat=len(split)):
        assignment = dict(zip(split, values))
        matches = sum(all(assignment[i] == v for i, v in cube.items()) for cube in cubes)
        histogram[matches] += 1
    require(histogram == {1: 2 ** len(split)}, f"branch coverage failed: {dict(histogram)}")
    print(f"partition {2 ** len(split)}/{2 ** len(split)}, unique matches")


def check_leaf(n, rows, entry):
    cube = normalize_cube(entry["fixed"], n)
    columns, rhs = ray(n, rows, entry["nonzero_y"])
    ceiling = box_max(columns, cube)
    require(type(entry["lhs_max"]) is int and ceiling == entry["lhs_max"], "incorrect ceiling")
    require(type(entry["rhs_int"]) is int and rhs == entry["rhs_int"], "incorrect RHS")
    require(ceiling < rhs, "nonpositive contradiction gap")
    return cube, ceiling, rhs


def negatives(n, rows, tree, split):
    from copy import deepcopy

    def expect_reject(label, check):
        try:
            check()
        except ValueError as exc:
            print(f"reject {label}: {exc}")
        else:
            raise ValueError(f"mutation accepted: {label}")

    leaves = list(tree.values())
    cubes = [normalize_cube(entry["fixed"], n) for entry in leaves]
    expect_reject("dropped leaf", lambda: partition(cubes[:-1], split))
    expect_reject("duplicate leaf", lambda: partition(cubes + cubes[-1:], split))
    wrong_polarity = [dict(cube) for cube in cubes]
    wrong_polarity[-1][529] ^= 1
    expect_reject("flipped final split", lambda: partition(wrong_polarity, split))
    wrong_column = deepcopy(leaves[0])
    wrong_column["fixed"] = {"2637": 1}
    expect_reject("one-based variable shift", lambda: check_leaf(n, rows, wrong_column))
    wrong_weight = deepcopy(leaves[0])
    index, weight = next((i, w) for i, w in wrong_weight["nonzero_y"] if rows[i][1] != "=")
    wrong_weight["nonzero_y"].remove([index, weight])
    wrong_weight["nonzero_y"].append([index, -weight])
    expect_reject("flipped inequality sign", lambda: check_leaf(n, rows, wrong_weight))
    wrong_row = deepcopy(leaves[0])
    wrong_row["nonzero_y"][0][0] = -1
    expect_reject("negative row", lambda: check_leaf(n, rows, wrong_row))
    wrong_rhs = deepcopy(leaves[0])
    wrong_rhs["rhs_int"] += 1
    expect_reject("wrong RHS", lambda: check_leaf(n, rows, wrong_rhs))


def transfer(n, instances, multipliers, split):
    base = instances[2]
    schema = [(terms, sign) for terms, sign, _ in base]
    assignments = list(product((0, 1), repeat=len(split)))
    subcubes = list(product((None, 0, 1), repeat=len(split)))
    for number, rows in instances.items():
        require([(terms, sign) for terms, sign, _ in rows] == schema,
                f"type {number} differs in coefficients or relation")
        changed = [i for i, (a, b) in enumerate(zip(base, rows)) if a[2] != b[2]]
        print(f"type {number}: matrix identical, changed RHS {len(changed)}")
        closed = set()
        for name, support in multipliers.items():
            columns, rhs = ray(n, rows, support)
            fits = []
            for pattern in subcubes:
                cube = {i: v for i, v in zip(split, pattern) if v is not None}
                gap = rhs - box_max(columns, cube)
                if gap > 0:
                    fits.append((pattern, gap))
            weakest = [(p, gap) for p, gap in fits if not any(
                p != q and all(b is None or a == b for a, b in zip(p, q)) for q, _ in fits
            )]
            for pattern, gap in weakest:
                print(f"  {name}: cube={pattern}, gap={gap}")
                closed.update(a for a in assignments if all(y is None or x == y for x, y in zip(a, pattern)))
        print(f"  closed {len(closed)}/{len(assignments)}; open {sorted(set(assignments) - closed)}")


def main():
    require(__debug__, "the reused OPB reader requires non-optimized Python")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("opb_dir", type=Path)
    parser.add_argument("omega_dir", type=Path)
    args = parser.parse_args()

    models = {}
    for k in (1, 2, 4, 5):
        raw = (args.opb_dir / f"shell0_refined{k}.opb").read_bytes()
        print(f"sha256 {sha256(raw).hexdigest()} shell0_refined{k}.opb")
        n, rows = read_rows(raw)
        require(n == 3082 and len(rows) == 7448, "unexpected model size")
        models[k] = rows

    two = read_json(args.omega_dir / "refined2_tree_farkas_cert.json")
    five = read_json(args.omega_dir / "refined5_farkas_cert.json")
    require(len(two) == 5, "unexpected number of refined2 leaves")
    cubes = []
    for name, payload in two.items():
        cube, ceiling, rhs = check_leaf(n, models[2], payload)
        cubes.append(cube)
        print(f"{name}: fixed={cube}, rows={len(payload['nonzero_y'])}, {ceiling} < {rhs}, gap={rhs - ceiling}")
    split = (2636, 2947, 2693, 529)
    require(set(split) == set().union(*[set(c) for c in cubes]), "unexpected split variables")
    partition(cubes, split)
    negatives(n, models[2], two, split)
    five_columns, five_rhs = ray(n, models[5], five["nonzero_y"])
    require(five["opb"] == "shell0_refined5.opb", "incorrect type 5 input label")
    require(box_max(five_columns, {}) == five["lhs_int_max"] < five_rhs == five["rhs_int"],
            "old type 5 control failed")
    print("EXACT_REFINED2_PASS; REFINED5_CONTROL_PASS")
    print(f"transfer assignment column order (zero-based): {split}")
    multipliers = {f"2.{i}": leaf["nonzero_y"] for i, leaf in enumerate(two.values(), 1)}
    multipliers["5"] = five["nonzero_y"]
    transfer(n, models, multipliers, split)
    print("TRANSFER_AUDIT_PASS")


if __name__ == "__main__":
    main()
