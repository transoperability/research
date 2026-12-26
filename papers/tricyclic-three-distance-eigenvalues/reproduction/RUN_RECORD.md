# Verification Run Record

**Manuscript:** Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues  
**Version:** 1.0.1  
**Date:** 2026-12-25  
**Concept DOI:** https://doi.org/10.5281/zenodo.25622520 (supersedes v1.0.0: https://doi.org/10.5281/zenodo.25622521)

## 1. Paired C99 and Python Exhaustive Search

### Commands

```bash
gcc -O2 -Wall -Wextra -Werror tricyclic_distance_search.c -o /tmp/tricyclic_distance_search
/tmp/tricyclic_distance_search
python3 -I -S -B -W error tricyclic_distance_search.py
python3 -O -I -S -B -W error tricyclic_distance_search.py
```

### Results

- **C99 binary (`/tmp/tricyclic_distance_search`):** exit `0`, stderr `0` bytes.
- **Python standard mode (`python3 -I -S -B -W error tricyclic_distance_search.py`):** exit `0`, stderr `0` bytes.
- **Python optimized mode (`python3 -O -I -S -B -W error tricyclic_distance_search.py`):** exit `0`, stderr `0` bytes.
- **Canonical-set equality check:** verified exact bijection between the 8 enumerated surviving skeletons and the 8 searched skeleton definitions in both C99 and Python.
- **Byte-identical stdout across all three runs:**
  - SHA-256: `c0f4efbc2657a50a418788062d3f99d34ea6cbbf53918bc0f323d097a4ec1431`
  - FNV-1a 64-bit digest: `af6db3e886cbfeb8`

### Negative Controls and CLI Rejection

| Command | Exit Code | Observed Behavior |
|---|---|---|
| `/tmp/tricyclic_distance_search --negative 1` | `1` | Detects injected skeleton count mismatch |
| `/tmp/tricyclic_distance_search --negative 2` | `1` | Detects injected CHECK2 grid-count mismatch |
| `/tmp/tricyclic_distance_search --negative 3` | `1` | Detects injected obstruction-count mismatch |
| `/tmp/tricyclic_distance_search --bogus` | `2` | Rejects unrecognized CLI flag on stderr |
| `python3 -I -S -B -W error tricyclic_distance_search.py --negative 1` | `1` | Detects injected skeleton count mismatch |
| `python3 -I -S -B -W error tricyclic_distance_search.py --negative 2` | `1` | Detects injected CHECK2 grid-count mismatch |
| `python3 -I -S -B -W error tricyclic_distance_search.py --negative 3` | `1` | Detects injected obstruction-count mismatch |
| `python3 -I -S -B -W error tricyclic_distance_search.py --bogus` | `2` | Rejects unrecognized CLI flag on stderr |

## 2. Independent Checker (`check_independent_tricyclic_distance.py`)

### Quick Mode Dual-Mode Byte Identity (Executed Locally on v1.0.1)

- `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick` — exit `0`, stderr `0` bytes.
- `python3 -O -I -S -B -W error check_independent_tricyclic_distance.py --quick` — exit `0`, stderr `0` bytes.
- Byte-identical stdout SHA-256: `f4c2eadc53ef2750074a00bbfbfc7a37427648dc96d987500d22aad1ca6cd0df`.

### Mutation Controls and CLI Rejection (Executed Locally on v1.0.1)

| Command | Exit Code | Observed Behavior |
|---|---|---|
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 1` | `1` | Weakening path bound 10 -> 8 triggers 32 violations |
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 2` | `2` | Rejects Part-B-only mutation under `--quick` on stderr |
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 3` | `2` | Rejects Part-B-only mutation under `--quick` on stderr |
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 4` | `1` | Perturbed K2,4 polynomial fails exact check |
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --bogus` | `2` | Rejects unrecognized CLI flag on stderr |

Note: Full-mode Part A/B/C logic (953 random paths, 142,127 symmetry-reduced graphs, 179,164 Part C graphs) is unchanged from v1.0.0; only the CLI guard rejecting `--quick --mutate 2|3` was added.

## 3. Archival Lean 4 File

- `TricyclicDistance.lean` (Lean 4.35 pure `Init`, 12 supporting lemmas) included unmodified; not re-compiled locally because `lean` is not installed in the build environment.

## 4. Deposited PDF Build

- File: `Jung_2026_tricyclic-three-distance-eigenvalues_1.0.1.pdf`
- Pages: 8 (A4, 595.276 x 841.89 pts)
- Bytes: 332138
- SHA-256: `5d000ad9e44252cc6c7a1cf84709057d505528bb60999f0e1c6cb4fb65c920b6`
- Producer: pdfTeX-1.40.24
- LaTeX log: CLEAN_LOG (0 warnings, 0 overfull/underfull hboxes across 3 passes)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25652039
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
