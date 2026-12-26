"""Replay the refined5 Farkas certificate from the original OPB, in integers."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re


def read_rows(raw):
    header, *body = raw.decode("ascii").splitlines()
    dimensions = re.fullmatch(
        r"\* #variable=\s*(\d+) #constraint=\s*(\d+) #equal=\s*(\d+) intsize=\s*\d+",
        header,
    )
    n_vars, n_rows, n_equal = map(int, dimensions.groups())
    rows = []
    for line in body:
        if not line.strip() or line.lstrip().startswith("*"):
            continue
        lhs, op, rhs = re.fullmatch(r"(.*?)\s*(>=|<=|=)\s*([+-]?\d+)\s*;\s*", line).groups()
        tokens = lhs.split()
        assert len(tokens) % 2 == 0
        terms = []
        for weight, label in zip(tokens[::2], tokens[1::2]):
            assert re.fullmatch(r"x[1-9]\d*", label)
            variable = int(label[1:])
            assert variable <= n_vars
            terms.append((variable - 1, int(weight)))
        rows.append((terms, op, int(rhs)))
    assert len(rows) == n_rows and sum(op == "=" for _, op, _ in rows) == n_equal
    return n_vars, rows


def replay(n_vars, rows, multipliers):
    columns = [0] * n_vars
    rhs_sum = 0
    seen = set()
    for index, weight in multipliers:
        assert type(index) is int and 0 <= index < len(rows) and index not in seen
        assert type(weight) is int and weight != 0
        seen.add(index)
        terms, op, rhs = rows[index]
        assert op == "=" or (op == ">=" and weight > 0) or (op == "<=" and weight < 0)
        for variable, coefficient in terms:
            columns[variable] += weight * coefficient
        rhs_sum += weight * rhs
    return sum(max(0, value) for value in columns), rhs_sum


def main():
    if not __debug__:
        raise SystemExit("Run without Python optimization so certificate checks stay enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("opb", type=Path)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    opb = args.opb.read_bytes()
    certificate = args.certificate.read_bytes()
    payload = json.loads(certificate)
    assert payload["opb"] == args.opb.name
    size, rows = read_rows(opb)
    selected = payload["nonzero_y"]
    ceiling, rhs = replay(size, rows, selected)
    print(f"opb_sha256={sha256(opb).hexdigest()} cert_sha256={sha256(certificate).hexdigest()}")
    print(f"variables={size} rows={len(rows)} multipliers={len(selected)}")
    print(f"box_upper={ceiling} required_lower={rhs} gap={rhs - ceiling}")
    assert ceiling == payload["lhs_int_max"] and rhs == payload["rhs_int"]
    assert ceiling < rhs
    print("EXACT_FARKAS_PASS")


if __name__ == "__main__":
    main()
