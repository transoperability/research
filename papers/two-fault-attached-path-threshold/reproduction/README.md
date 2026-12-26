# The sharp attached-path threshold in two-fault zero forcing

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Keywords:** fault-tolerant zero forcing, forts, attached paths
- **Version:** 1.0.13 (24 December 2026; post-release review; concept DOI: `10.5281/zenodo.24866796`, prior v1.0.12 DOI: `10.5281/zenodo.25572766`, earlier v1.0.8 DOI: `10.5281/zenodo.25548720`, v1.0.7 DOI: `10.5281/zenodo.25270430`)

## Verification

From the extracted archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -I -B verification/verify_k3_sharpness.py
python3 -I -B verification/verify_k4_sharpness.py
python3 -I -B verification/verify_all_k_sharpness.py
python3 -I -B verification/verify_nonmonotone_profile_v107.py
python3 -I -B verification/verify_seed_rigidity_dp_v109.py
python3 -I -B verification/verify_cross_fault_universality_v110.py
python3 -I -B verification/verify_cross_fault_seed_rigidity_v111.py
python3 -I -B verification/indep_check.py 44148
cc -O2 -o /tmp/fzf verification/fzf.c
```

`verification/verify.py` has no `--full` flag; compile `verification/fzf.c` directly to reproduce the exhaustive order sweeps summarized in Appendix A. The general stabilization theorem is proved by hand in `inputs/attached-path-stabilization.md`; sharpness of `2k + 1` is proved by Theorem 1 (`k >= 3`), together with `C_5` at `k = 1` and §2 at `k = 2`. No Lean 4 formalization is included in this archive.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25572766

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613439
