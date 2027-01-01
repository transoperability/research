# Compact preferred and stage signatures separate from stable signatures at every order from ten

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Institutional URLs: https://www.transoperability.com/ · https://www.transoperability.org/  
Version: 1.0.2 (base version 1.0.1)

## Contents

- `paper/main.pdf` — compiled manuscript.
- `paper/main.tex` — LaTeX source (including TikZ Figure 1 and Section 5 on forced stable extensions, superset realizers, and minimum stable completion).
- `certificates/compact_af_sec62_inf_proof.md` — summary of baseline Lean 4 and Python/LRAT certificates plus Section 5 verification scope.
- `proof_files/CompactAFBeyond.lean` — baseline Lean 4 formalization of Theorems 2 and 3 (byte-identical to v1.0.1).
- `proof_files/CompactAFSec62Inf.lean` — baseline Lean 4 formalization of Theorem 1 (byte-identical to v1.0.1).
- `raw/n10_nostb.lrat.xz` — compressed LRAT refutation for $S_{10}$ (byte-identical to v1.0.1).
- `raw/n10_k2_nostb.lrat.xz` — compressed LRAT refutation for $S'_{10}$ (byte-identical to v1.0.1).
- `verification/mapping_compact_af_sec62_inf.md` — claim-to-artifact verification mapping.
- `verification/verify_compact_af_sec62_inf.py` — standalone Python 3 verifier for Theorems 1–3, lifted orders $n=10..14$, Condition (A) across $n=10..20$, secondary witness $S'_{10}$, and LRAT replay.
- `verification/verify_stable_completion_and_counts.py` — standalone Python 3 exact integer verifier for Section 5 (column counts $N(S_{10}) = 177{,}192{,}271{,}872$, Condition (A) forcing vs. single-column exclusions, canonical attainment $\Delta_{\mathrm{stb}}(S_n) = 1$ for $n=10..14$, closed-form $N(S_n)$ for $n=10..13$, and secondary witness $S'_{10}$).
- `witnesses/sec62_inf_witnesses.json` — witness attack masks and prescribed families (byte-identical to v1.0.1).

## Replay

Run from this unpacked root directory:

```bash
shasum -a 256 -c SHA256SUMS
python3 -I -B verification/verify_compact_af_sec62_inf.py
python3 -I -B -O verification/verify_compact_af_sec62_inf.py
python3 -I -B verification/verify_stable_completion_and_counts.py
python3 -I -B -O verification/verify_stable_completion_and_counts.py
```

Where Lean 4.35.0 is installed, the baseline formalizations of Theorems 1–3 (which do not cover Section 5) can additionally be rechecked via:

```bash
"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFBeyond.lean
"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62Inf.lean
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25227398
