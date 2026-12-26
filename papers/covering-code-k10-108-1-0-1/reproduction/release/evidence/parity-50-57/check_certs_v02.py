"""Bind the certificates to OPBs and check exact contradiction and branch coverage."""

import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys

from check_refined_tree_v01 import box_max, check_leaf, normalize_cube, ray, read_json, read_rows, require


def assignment_count(cubes, split):
    require(all(set(cube) <= split for cube in cubes), "unknown split column")
    for first, second in combinations(cubes, 2):
        require(any(first[i] != second[i] for i in first.keys() & second.keys()),
                f"overlapping cubes: {first}, {second}")
    return sum(1 << (len(split) - len(cube)) for cube in cubes)


def completed_partition(cubes, label):
    split = set().union(*cubes)
    closed = assignment_count(cubes, split)
    total = 1 << len(split)
    require(closed == total, f"{label} covers {closed}/{total}")
    print(f"{label}: split_columns={len(split)} disjoint_cubes={len(cubes)} coverage={closed}/{total}")
    return split


def must_reject(cubes, name):
    try:
        completed_partition(cubes, name)
    except ValueError as exc:
        print(f"rejected {name}: {exc}")
    else:
        raise ValueError(f"accepted {name}")


def load_opb(directory, stem):
    opb = directory / (stem + ".opb")
    raw = opb.read_bytes()
    n, rows = read_rows(raw)
    require(n == 3082 and len(rows) == 7448, "OPB dimensions")
    checksum = sha256(raw).hexdigest()
    print(f"OPB {opb.name} SHA256={checksum} variables={n} rows={len(rows)}")
    return opb.name, checksum, n, rows


def bind(payload, model):
    name, checksum = model[:2]
    require(payload["opb"] == name and payload["sha256"] == checksum,
            f"OPB binding mismatch for {name}")


def verify_leaves(model, leaves):
    n, rows = model[2:]
    cubes = []
    for name, leaf in leaves.items():
        cube, upper, lower = check_leaf(n, rows, leaf)
        print(f"{name}: fixed={cube} nz={len(leaf['nonzero_y'])} upper={upper} lower={lower} gap={lower-upper}")
        cubes.append(cube)
    return cubes


def verify_refined1(opb_dir, omega_dir):
    model = load_opb(opb_dir, "shell0_refined1")
    first = read_json(omega_dir / "refined1_x2797_1_farkas_cert.json")
    second = read_json(omega_dir / "refined1_x2684_x2923_farkas_certs.json")
    for payload in (first, second):
        bind(payload, model)
    require(first["unconditional"] is True, "unexpected first certificate scope")
    extra = {}
    for key, variable in (("x2684_1", "x2685"), ("x2923_1", "x2924")):
        payload = second["certs"][key]
        require(payload["unconditional"] is True and payload["opb_var"] == variable,
                f"incorrect single-fixing metadata: {key}")
        extra[key] = payload["cert"]
    partial_cubes = verify_leaves(model, {"x2797_1": first["cert"], **extra})
    require(partial_cubes == [{2797: 1}, {2684: 1}, {2923: 1}], "unexpected single-fixing leaves")

    status = read_json(omega_dir / "PARTIAL_TREE_shell0_refined1_refined1_1125.json")
    bind(status, model)
    prefix = normalize_cube(status["pre_fixed"], model[2])
    require(len(prefix) == 22 and set(prefix.values()) == {0}, "unexpected prefix")
    tails = [normalize_cube(leaf, model[2]) for leaf in status["infeas_leaves"]]
    require(tails == [prefix | {731: 1}, prefix | {731: 0}] and not status["open_leaves"],
            "conditional search tree is not the expected two leaves")
    require(assignment_count(tails, set(prefix) | {731}) == 2, "conditional coverage")
    print("conditional search JSON covers 2/2 under its 22-fixing prefix; no integer multipliers in that JSON")

    final = omega_dir / "refined1_tree_farkas_cert.json"
    if not final.is_file():
        print("REFINED1_COMPLETE_CERT_PENDING")
        return False
    payload = read_json(final)
    bind(payload, model)
    cubes = verify_leaves(model, payload["leaves"])
    completed_partition(cubes, "refined1")
    must_reject(cubes[:-1], "missing leaf")
    must_reject(cubes + [cubes[0]], "duplicate leaf")
    print("REFINED1_EXACT_COMPLETE")
    return True


def main():
    require(__debug__, "run this checker without Python optimization")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("opb_dir", type=Path)
    parser.add_argument("omega_dir", type=Path)
    args = parser.parse_args()
    two = load_opb(args.opb_dir, "shell0_refined2")
    expected_two_hash = "dc50e9ddf2036e21b6cea9512edd767c7034cb38df84ce8d4e45dc214d56fad3"
    require(two[1] == expected_two_hash, "historical refined2 certificate uses an external hash binding")
    payload = read_json(args.omega_dir / "refined2_tree_farkas_cert.json")
    completed_partition(verify_leaves(two, payload), "refined2")

    five = load_opb(args.opb_dir, "shell0_refined5")
    expected_five_hash = "bb40ec10c635c828a537757d2796e5f72ef76b6d9a006e9e5c7214c53ed2e52a"
    require(five[1] == expected_five_hash, "refined5 OPB hash mismatch")
    payload = read_json(args.omega_dir / "refined5_farkas_cert.json")
    require(payload["opb"] == five[0], "refined5 OPB filename mismatch")
    columns, lower = ray(*five[2:], payload["nonzero_y"])
    upper = box_max(columns, {})
    require(upper == payload["lhs_int_max"] < lower == payload["rhs_int"], "refined5 contradiction")
    print(f"refined5: full_box upper={upper} lower={lower} gap={lower-upper}")

    fourth = load_opb(args.opb_dir, "shell0_refined4")
    payload = read_json(args.omega_dir / "refined4_tree_farkas_cert.json")
    bind(payload, fourth)
    completed_partition(verify_leaves(fourth, payload["leaves"]), "refined4")
    verify_refined1(args.opb_dir, args.omega_dir)


if __name__ == "__main__":
    main()
