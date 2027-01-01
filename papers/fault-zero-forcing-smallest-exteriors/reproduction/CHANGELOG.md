## 1.0.3 — 2026-12-16
- Added the 14-vertex six-fault witness `Q_6` (pendant lengths `(1, 7, 0)`, `Z_6(G_{12}(Q_6)) = 23`, `Z_6(G_{13}(Q_6)) = 24`, `Z_6(G_{14}(Q_6)) <= 24`) in Example 1 and Proposition 2 of `paper/main.tex`, establishing the upper bound `<= 14` for six faults while keeping minimality `<= 13` open.
- Added Proposition 3 (`General k-fault upper bounds on Q_k`) in `paper/main.tex`, giving an explicit fort-intersection proof that `Z_k(G_{2k}(Q_k)) <= 4k - 1` and `Z_k(G_r(Q_k)) <= 4k` (`r in {2k+1, 2k+2}`) for all `k >= 3`.
- Extended `verification/verify_witnesses_pure.py` to cover `Q_3`, `Q_4`, `Q_5`, and `Q_6` (12 witness checks + 3 negative controls, deterministic across `-I -B` and `-I -B -O`).
- Updated `README.md`, `CITATION.cff`, `RUN_RECORD.md`, and recomputed `SHA256SUMS`.

## 1.0.2 — 2026-12-16
- Added the 12-vertex five-fault witness `Q_5` (pendant lengths `(1, 5, 0)`, `Z_5(G_{10}(Q_5)) = 19`, `Z_5(G_{11}(Q_5)) = Z_5(G_{12}(Q_5)) = 20`) as Proposition 2 in `paper/main.tex`, establishing the upper bound `<= 12` for five faults while explicitly noting that minimality `<= 11` remains open.
- Added `verification/verify_witnesses_pure.py`: an independent pure-Python stdlib-only lazy fort-learning verifier (zero floating-point literals, zero `assert`, zero `/`, deterministic across Python optimization flags) covering `Q_3`, `Q_4`, and `Q_5` plus two negative-control rejections.
- Converted `verification/ext.c`, `verification/ext_sym.c`, `verification/fort.c`, `verification/fzf.c`, and `verification/zk.c` to standalone zero-argument `int main(void)` entrypoints, removed legacy shell scripts (`sweep.sh`, `run9.sh`), updated `verification/verify.py` and `verification/verify_c5.py` to fall back to `gcc` when `clang` is not installed and clean up temporary build directories.
- Aligned `README.md`, `CITATION.cff`, `paper/main.tex` PDF metadata (`hidelinks`), homepages, and keywords, and recomputed `SHA256SUMS`.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## Second scrub pass — 2026-12-07

Packaging cleanup only; results unchanged.

- `verification/fzf.c`, line 1: the leading comment lost an internal work-card label and a seat name; the mathematical question it states is unchanged.
- `SHA256SUMS` recomputed.

## Provenance note — public re-issue, 2026-12-07

This record was re-issued after a security review of the public archive. The following
internal working identifiers were removed from the public package. No mathematical
claim, certificate, witness or verification result was changed.

- `inputs/SEAL_MIN_EXTERIOR_2K3.md` and `inputs/SEAL_K4.md` rewritten as clean English prediction records; internal working identifiers, timestamps and working-language notes removed. Predictions and falsification conditions unchanged.
- `paper/main.tex`: SHA-256 prefixes updated to the new digests; PDF recompiled.

All SHA-256 manifests inside the package were recomputed.
- `paper/main.pdf`: document properties (Title/Author/Subject/Keywords) set to match the record metadata, so the file itself carries the author. No recompilation; page content unchanged.

# Changelog

## 1.0.0 — 2026-12-06
- First public release.
