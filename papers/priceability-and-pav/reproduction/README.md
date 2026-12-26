# Priceable max-PAV fails Hare and strict Droop core stability at every committee size from nine

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Zenodo record: https://doi.org/10.5281/zenodo.24984758

## Contents

- `paper/main.pdf` — compiled manuscript (version `1.0.4`).
- `paper/main.tex` — LaTeX source.
- `certificates/k8_farkas_certs.json` — 35 exact rational Farkas infeasibility certificates for eight seats.
- `raw/REPORT.md` — original verification scope summary.
- `verification/PriceableMaxPav.lean` — Lean 4.35.0 kernel-checked arithmetic proofs (preserved unchanged from `1.0.3`).
- `verification/lean_scope.md` — scope of Lean 4 declarations.
- `verification/verify_priceable_max_pav_20261203.py` — primary exact `Fraction` verifier (43 checks).
- `verification/verify_k9_threshold_and_sec6.py` — standalone exact `Fraction` verifier for the \(k=8\to9\) threshold, five-line \(k=9\) reader check, and Section 6 disjoint-supporter \(2q\) / \(1/6\) proof (7 checks).
- `witnesses/k8_farkas_certs.json` — witness copy of the 35 eight-seat certificates.
- `witnesses/pmp_witnesses.json` — witness parameters for \(k=9,\ldots,17\) and \(k\geq18\).
- `SHA256SUMS` — SHA-256 checksums for every non-checksum file in the bundle.

## Replay

Run from the unpacked archive root:

```bash
shasum -a 256 -c SHA256SUMS
"$HOME/.elan/bin/lean" -DwarningAsError=true verification/PriceableMaxPav.lean
python3 -I -B verification/verify_priceable_max_pav_20261203.py
python3 -I -B -O verification/verify_priceable_max_pav_20261203.py
python3 -I -B verification/verify_k9_threshold_and_sec6.py
python3 -I -B -O verification/verify_k9_threshold_and_sec6.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25236881
