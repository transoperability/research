# Linear Bounds and Laminar Chords for Vertex-Deleted Perfect Matchings

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, www.transoperability.com)
Version: 1.0.5 · January 2, 2027

Companion archive to the manuscript extending Xiaoling He, *Two conjectures on perfect matchings in vertex-deleted subgraphs* (`arXiv:2612.41226v1`).

## Contents

- `paper/linear-bounds-laminar-chords-vertex-1.0.5.pdf` — compiled A4 manuscript (byte-identical to the standalone release PDF).
- `paper/main.tex` — LaTeX source.
- `verify_he_bounds.py` — pure Python 3 integer verifier (zero external dependencies).
- `verify_he_bounds.c` — float-free ISO C99 mirror of the Python verifier.
- `he_bounds_certificates.lean` — pure `Init` Lean 4.35.0 certificate definitions (unchanged from v1.0.0; `t08` retains 254; not re-run without Lean).
- `CITATION.cff` — citation metadata.
- `CHANGELOG.md` — version history.
- `SHA256SUMS` — SHA-256 manifest for every other file in this archive.

## Quick Verification

Run from the top folder of the unpacked archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_he_bounds.py
python3 -I -B -O verify_he_bounds.py
```

Negative controls (`--negative 1` through `--negative 4`) each exit with status `1`:

```bash
for k in 1 2 3 4; do python3 -I -B verify_he_bounds.py --negative "$k"; done
```

Optional C99 cross-check:

```bash
gcc -std=c99 -Wall -Wextra -Werror -O2 verify_he_bounds.c -o /tmp/verify_he_bounds
/tmp/verify_he_bounds
```

Optional deep exhaustive search for row 9 `(0,3,4)` (`CHECK_9_P3S4_EXACT_DFS`, `max_A=18`, `20,618,761` nodes; machine-independent node count; seconds to tens of seconds in ISO C99 `-O2`, minutes in Python):

```bash
/tmp/verify_he_bounds --deep
```

## Version Lineage

- Concept DOI (all versions): https://doi.org/10.5281/zenodo.25732776
- Previous version (v1.0.4): https://doi.org/10.5281/zenodo.25862066
- Previous version (v1.0.3): https://doi.org/10.5281/zenodo.25860665
- Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25742030
- Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25737966
- Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25732777

## Build Checksums (v1.0.5)

- Manuscript PDF (`paper/linear-bounds-laminar-chords-vertex-1.0.5.pdf`): 9 pages, A4 (`595.276 x 841.89 pts`), `144431` bytes, SHA-256 `cdfcb3e1180e1a55e34c2832861f2454d026159d81f9d3b5847a23e0f62ce5c0`
- LaTeX source (`paper/main.tex`): SHA-256 `af3d1341950ea0d0e6aa43d97b1019585475fbecb6e7433cb379bcdfa8a98dbe`
- `SHA256SUMS` lists the SHA-256 digests of every other file in this archive.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25874835

## Final deposited PDF

The deposited file paper/linear-bounds-laminar-chords-vertex-1.0.5.pdf was typeset again with its version DOI on page 1: 144431 bytes, SHA-256 cdfcb3e1180e1a55e34c2832861f2454d026159d81f9d3b5847a23e0f62ce5c0. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
