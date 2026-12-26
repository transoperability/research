# Verification and replay results

| Check | Result |
| --- | --- |
| `python3 -I -B verify.py` and `python3 -I -B -O verify.py` | PASS, identical deterministic stdout across manifest, inclusion-exclusion, `d=8` covers, small base bounds, and `d=5,6` premises |
| `premises/verify_small_bases.cpp` (`-O0` and `-O3`, no args) | PASS, identical deterministic stdout across `n14d3`, `n15d4`, `n17d4` |
| `hhw7/consume_dag_v02.cpp` (`-O0` and `-O3`, no args) | PASS, identical deterministic stdout on `V15_AUTO_v01.cert` (116,093 nodes, 114,751 reachable) |
| `hhw8/stream_check_v02.cpp` & `stream_check_v04.cpp` (`-O0` and `-O3`, no args) | PASS, identical deterministic self-test stdout |
| `lean HHWBoundary.lean` | PASS, formal upper-bound checks |

All twelve companion streams were decompressed and checked for original basename, size and SHA-256 in the archived run (`hhw8/CONSUMPTION_v03.json`). Prior stream checks are listed in the [evidence inventory](hhw8/COMPANION.md) and the archived records linked there.

## Script checks (2026-12-22)

Every Python script in the archive was run with `python3 -I -B` and `python3 -I -B -O`: exit status 0 and identical output in both modes. `hhw8/audit_external_leaves_v03.py` reads the external streams, which are not in this archive; it reports that it was not run.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25531922
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
