# Complementation Duality and Primorial Rescues in Unitary Practical Numbers

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Web: https://www.transoperability.com
ORCID: https://orcid.org/0009-0007-6512-3326
Version: 1.0.6 (January 1, 2027)
Concept DOI: https://doi.org/10.5281/zenodo.25312536
Previous public versions: v1.0.5 (https://doi.org/10.5281/zenodo.25772743), v1.0.4 (https://doi.org/10.5281/zenodo.25729490), v1.0.3 (https://doi.org/10.5281/zenodo.25678999), v1.0.2 (https://doi.org/10.5281/zenodo.25673375), v1.0.1 (https://doi.org/10.5281/zenodo.25654159), v1.0.0 (https://doi.org/10.5281/zenodo.25312537)

## Contents
- `paper/main.pdf` / `paper/main.tex` — Revised manuscript (6 pp., A4, 0 warnings/errors/overfull boxes) with classical citations (Srinivasan, Stewart, Sierpiński, Schwab–Thompson), defined primorial notation `m_k`, a `Sharp LB` column in Table 1 (19 rows through `m_7 = 510510`, `c = 2, 3, 4`), clarified Abstract scope, the earlier sub-maximal triangular-equality failure `(30, 2, 113)`, and the `m_7 = 510510` extension `c = 5, 6, 7, 8`.
- `evidence/verify.py` — Stdlib-only pure-integer AST-audited verifier (`ast=(0, 0, 0, 0, 0, 0, 0)`) covering `id_checks=186`, `full_cases=10`, exact asserted `endpoint_cases=3`, `table_cases=16` up to `m_6 = 30030`, `m30030_c3_L56=15`, and negative controls (`0` on pass, `1` on fail, `2` on invalid args).
- `evidence/verify_m7.py` — Pure-integer `numpy` (`int16`/`int32`, zero floats; tested with `numpy 2.1.3`) AST-audited companion verifier (`ast=(0, 0, 0, 0, 0, 0, 0)`) covering the seven `m_7 = 510510` rows (`c = 2..8`), the witness `x = 488374 * 6967273 + 6967271`, the earlier sub-maximal failure `(30, 2, 113)`, and negative controls (`--negative` exits `1`, invalid args exit `2`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Requirements
- Python 3.9+ (standard library only for `evidence/verify.py`).
- `numpy` (tested with `numpy 2.1.3`) for `evidence/verify_m7.py`.

## Reproducing the Check
```bash
python3 -I -B evidence/verify.py
python3 -O -I -B evidence/verify.py
python3 -I -B evidence/verify_m7.py
python3 -O -I -B evidence/verify_m7.py
python3 -I -B evidence/verify_m7.py --negative
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25870222
