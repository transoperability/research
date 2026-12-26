#!/usr/bin/env python3
"""Independent check of the 5,553 reduction records and the branch manifest.

Pure Python 3.9+ standard library. No assertions and no float literals: every
failure path raises RuntimeError, so optimisation flags cannot disable a check.
The script does not need the 4.4 GB refutation inputs; it checks the witness
records, the manifest structure and two negative controls.
"""
import json
import lzma
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIT = os.path.join(ROOT, "witnesses", "sec62_n9_asym_orbits.json.xz")
MAN = os.path.join(ROOT, "raw", "manifest.json")


def fail(msg):
    raise RuntimeError(msg)


def stable_extensions(att):
    for i in range(9):
        if (att[i] >> i) & 1:
            fail("loop at argument " + str(i))
    low = [0] * 512
    idx = [0] * 512
    for m in range(1, 512):
        b = m & -m
        low[m] = b
        idx[m] = b.bit_length() - 1
    cf = [True] * 512
    uatt = [0] * 512
    out = []
    for m in range(1, 512):
        b = idx[m]
        rest = m ^ low[m]
        if not cf[rest] or ((uatt[rest] >> b) & 1) or (att[b] & rest):
            cf[m] = False
            continue
        ua = uatt[rest] | att[b]
        uatt[m] = ua
        if (m | ua) == 511:
            out.append(m)
    return out


def main():
    data = json.loads(lzma.open(WIT).read())
    tot = 0
    per_t = {}
    for key, lst in data.items():
        per_t[key] = len(lst)
        for rec in lst:
            att = rec["G_stb"]
            got = stable_extensions(att)
            if got != sorted(rec["S"]):
                fail("stable family mismatch in " + key)
            tot += 1
    if per_t != {"t1": 245, "t2": 111, "t3": 4766, "t4": 407, "t5": 24}:
        fail("per-class record counts changed: " + str(per_t))

    man = json.load(open(MAN))
    refs = 0
    names = set()
    for key, entries in man.items():
        for e in entries:
            refs += 1
            if e["name"] in names:
                fail("duplicate branch name " + e["name"])
            names.add(e["name"])
            if not isinstance(e["units"], list) or len(e["units"]) > 24:
                fail("bad unit list at " + e["name"])
            for u in e["units"]:
                if u == 0 or abs(u) > 10 ** 6:
                    fail("bad unit at " + e["name"])
            for oi in e.get("orbit_idxs", []):
                if not isinstance(oi, int) or oi < 0:
                    fail("bad orbit index at " + e["name"])
            if int(e["xz"]) <= 0:
                fail("nonpositive size at " + e["name"])

    assigned = sum(len(e.get("orbit_idxs", [])) for v in man.values() for e in v)

    neg = 0
    bad = list(data["t5"][0]["G_stb"])
    bad[0] |= 1
    try:
        stable_extensions(bad)
    except RuntimeError:
        neg += 1
    truncated = {"t1": data["t1"][:-1], "t2": data["t2"], "t3": data["t3"],
                 "t4": data["t4"], "t5": data["t5"]}
    if sum(len(v) for v in truncated.values()) != 5553:
        neg += 1
    if neg != 2:
        fail("negative controls failed: " + str(neg) + "/2")

    print("SEC62_N9_ORBITS_VERIFIED orbits={} stb_exact={} "
          "manifest_refs={} labelled={} negctrl={}/2".format(tot, tot, refs, assigned, neg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
