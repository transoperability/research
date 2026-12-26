# Verification Run Record

**Manuscript:** Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues  
**Version:** 1.0.0  
**Date:** 2026-12-25

## 1. Paired C99 and Python Exhaustive Search

### Commands

```bash
gcc -O2 -Wall -Wextra -Werror tricyclic_distance_search.c -o tricyclic_distance_search
./tricyclic_distance_search
python3 -I -S -B -W error tricyclic_distance_search.py
python3 -O -I -S -B -W error tricyclic_distance_search.py
```

### Results

- **C99 binary (`./tricyclic_distance_search`):** exit `0`, stderr `0` bytes, runtime ~0.13 s.
- **Python standard mode (`python3 -I -S -B -W error tricyclic_distance_search.py`):** exit `0`, stderr `0` bytes, runtime ~5.27 s.
- **Python optimized mode (`python3 -O -I -S -B -W error tricyclic_distance_search.py`):** exit `0`, stderr `0` bytes, runtime ~5.27 s.
- **Byte-identical stdout across all three runs:**
  - SHA-256: `c0f4efbc2657a50a418788062d3f99d34ea6cbbf53918bc0f323d097a4ec1431`
  - FNV-1a 64-bit digest: `af6db3e886cbfeb8`

### Key Output Lines

```text
CHECK1_SKELS=15 GE2_LOOPS=7 SURVIVING=8
CHECK2_THM1_GRID=312
CHECK3_TRICYCLIC_TOTAL=153703 RK2=1 RK3=1
CHECK3_PER_SKEL=2517,19474,45278,37604,1178,8588,4712,34352
CHECK4_K24_MINPOLY=OK K2K_NOGO=6
TOTAL_FNV1A_64=af6db3e886cbfeb8
STATUS=PASS_ALL
```

### Negative Controls and CLI Rejection

| Command | Exit Code | Observed Behavior |
|---|---|---|
| `./tricyclic_distance_search --negative 1` | `1` | Detects injected skeleton count mismatch |
| `./tricyclic_distance_search --negative 2` | `1` | Detects injected K2,4 minimal-polynomial failure |
| `./tricyclic_distance_search --negative 3` | `1` | Detects injected obstruction-count mismatch |
| `./tricyclic_distance_search --bogus` | `2` | Rejects unrecognized CLI flag on stderr |
| `python3 -I -S -B -W error tricyclic_distance_search.py --negative 1` | `1` | Detects injected skeleton count mismatch |
| `python3 -I -S -B -W error tricyclic_distance_search.py --negative 2` | `1` | Detects injected K2,4 minimal-polynomial failure |
| `python3 -I -S -B -W error tricyclic_distance_search.py --negative 3` | `1` | Detects injected obstruction-count mismatch |
| `python3 -I -S -B -W error tricyclic_distance_search.py --bogus` | `2` | Rejects unrecognized CLI flag on stderr |

## 2. Independent Symmetry-Reduced and Unconditional Checker

### Full Mode (`python3 -I -S -B -W error check_independent_tricyclic_distance.py`)

- Exit `0`, stderr `0` bytes, runtime ~60.3 s.
- **Part A (Theorem 1 combinatorial core):** `953` random path instances tested, `0` violations.
- **Part B (Symmetry-reduced search, 8 surviving skeletons, orders <= 48):** `142,127` graphs checked; only hits with at most 3 distinct distance eigenvalues: `[(3, 'K2,4', 6, 8), (2, 'K4', 4, 6)]`.
- **Part C (Unconditional search, all 15 skeletons, core order <= 16):** `179,164` graphs checked; only hits: `[(3, 'K2,4', 6, 8), (2, 'K4', 4, 6)]`.
- **$K_{2,4}$ exact rational minimal polynomial:** verified `(D + 2I)(D^2 - 8D + 4I) = 0`.

### Quick Mode Dual-Mode Byte Identity

- `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick` — exit `0`, stderr `0` bytes.
- `python3 -O -I -S -B -W error check_independent_tricyclic_distance.py --quick` — exit `0`, stderr `0` bytes.
- Byte-identical stdout SHA-256: `f4c2eadc53ef2750074a00bbfbfc7a37427648dc96d987500d22aad1ca6cd0df`.

### Mutation Controls and CLI Rejection

| Command | Exit Code | Observed Behavior |
|---|---|---|
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 1` | `1` | Weakening path bound 10 -> 8 triggers 32 violations |
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --quick --mutate 4` | `1` | Perturbed K2,4 polynomial fails exact check |
| `python3 -I -S -B -W error check_independent_tricyclic_distance.py --bogus` | `2` | Rejects unrecognized CLI flag on stderr |

## 3. Manuscript Build

- 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex`: 8 pages, 0 warnings, 0 overfull boxes, 0 underfull boxes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25622521
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
