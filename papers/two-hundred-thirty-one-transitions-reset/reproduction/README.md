# Two Hundred Thirty-One Transitions: Reset Widths 34 and 35, Pre-Jump Width 173, and Quadruple Period-121 Return

**Author:** Henry Chan Jung (`0009-0007-6512-3326`), B2AGI · TRANSOPERABILITY  
**Version:** 1.0.2 (revision following post-release review of v1.0.0)  
**Concept DOI:** `10.5281/zenodo.25536678`  
**Previous version (v1.0.0):** `10.5281/zenodo.25536679`

## Contents

- `main.pdf` — Typeset manuscript (3 pages, A4)
- `main.tex` — LaTeX source
- `fig1_h170.png` — Window-width and macro-block evolution figure (`o = 170..231`, ending at `m = 5504`, unchanged from v1.0.0)
- `verify_h170.py` — Pure standard-library exact rational verifier (dual-mode compatible, zero floating-point arithmetic, zero `assert` statements; updated in v1.0.2 with strict CLI parsing, `--checks-345`, `--negative`, full 44-block reconstruction, unique trough check, and caption statistics)
- `CITATION.cff` — Citation metadata (`version: "1.0.2"`, `license: "CC-BY-4.0"`)
- `CHANGELOG.md` — Revision notes from v1.0.0 to v1.0.2
- `SHA256SUMS` — SHA-256 checksums for package files

## Verification

Run the structural checks, built-in negative control, or full verifier in isolated dual modes:

```bash
# Fast structural Checks 3-5 (offset formula, full 44-block sequence, feedback & caption stats)
python3 -I -S -B verify_h170.py --checks-345
python3 -I -B -O verify_h170.py --checks-345

# Built-in negative control (tampered o=231 reset upper bound 12356 -> 12357; exits 1)
python3 -I -S -B verify_h170.py --negative

# Full 5/5 replay (Checks 1-5; unsplit runtime exceeds 9 minutes)
python3 -I -S -B verify_h170.py
python3 -I -B -O verify_h170.py
```

Historical v1.0.0 full 5/5 stdout SHA-256 (with unchanged `alt_diff_sign` and `TRANSITIONS`): `7dc286f566581aea7095600fb411f93f9e332ff6975736ae5fb0339321bbe39f`. In v1.0.2, `--checks-345` (exit 0 in both modes, byte-identical stdout), `--negative` (exit 1), and unknown-arg rejection (exit 2) were executed directly; full Checks 1-2 were not re-executed end-to-end in this revision.

## Scope

Check 1 certifies outer positive brackets (`c_min - 1`, `c_max + 1`) and three interior nonpositive probe points (`c_min`, `c_max`, midpoint) at every listed transition pair `(m_o - 1, m_o)` for `1 <= o <= 231`. Check 2 certifies next-gap clearance at `k + 1` at left/mid/right of each recorded span and exhaustively checks the start boundary `m = 6`. Full interior continuity across every integer in each span and maximality at intermediate non-jump orders are not exhaustively scanned by `verify_h170.py` and are stated separately as Conjecture 4 in the manuscript.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25647530
