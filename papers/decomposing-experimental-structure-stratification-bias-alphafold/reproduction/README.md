# INTAKE-FLAG-08 (VITA 38) — Reproducibility Archive (1.0.0)

This archive packages the 4 data files as individual deterministic gzip files under `data/*.gz` (`data/*.tsv.gz`, `data/*.json.gz`) for release replay compatibility (`gzip` allow-list; no `tarfile`, no raw `.tsv`/`.json`).

**Figure optimization (1.0.0):** `paper/FIG2_ALPHAFOLD_PLDDT_7475_COLLIDER_DECOMPOSITION.png` is retained in place and re-saved at `1600×850` (64-color indexed PNG, no dithering, `99,424` bytes) so that the full archive stays below `0.95 MB` while keeping `paper/main.tex` rebuildable from source.

**Note on C99 checker:** `code/verify_vita38_c99_portable.c` was dropped in `1.0.0` because it expected uncompressed `.tsv` inputs. The three pure-Python standard-library verifiers listed below read `data/*.gz` directly via `gzip.open` and cover the same exact integer/rational counts.

## Reproduction

Run from the unpacked archive root with Python 3 (stdlib only, `-W error`):

```bash
sha256sum -c SHA256SUMS
python3 -I -B -W error code/verify_vita38_5zero_portable.py
python3 -I -B -O -W error code/verify_vita38_5zero_portable.py
python3 -I -B -W error code/verify_vita38_collider_decomp_addendum_5zero.py
python3 -I -B -O -W error code/verify_vita38_collider_decomp_addendum_5zero.py
python3 -I -B -W error code/verify_plddt_stratum_decomposition.py
python3 -I -B -O -W error code/verify_plddt_stratum_decomposition.py
```

The manuscript PDF, LaTeX source, all three Lean 4 files, all four `data/*.gz` files, and all three Python verifiers are byte-identical to `1.0.0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25378747
