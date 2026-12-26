# Verification Run Record (v1.0.2)

- Date: 2026-12-17
- Previous versions:
  - v1.0.1: `doi:10.5281/zenodo.25328877`
  - v1.0.0: `doi:10.5281/zenodo.25324613`
- Script: `verification/verify_two_plane_31_images.py`
- Script SHA-256: `476353207e486208ef66db847228d07945f4cc971f93de7f4044c1d80e9dcf65`
- Dual-mode replay: `python3 -I -B` vs `python3 -I -B -O` -> `DIFF=0`
- Stdout SHA-256: `ee3fea4e361da14ed3e2800061ba96cbd241d13cc2cb547c1c3910a3bed7b522`

## Recorded Output

```text
AST_HYGIENE_PASS real=0 div=0 assert=0 path=0
ALGEBRAIC_BOUNDS_PASS product_lb=25 transfer_ub=33 perry_ub=41
WITNESS_1_W_COL31_PASS roots=31 pos=16 neg=15 deg=+1 axial=9 pairs=465 max_contraction_le=1171426e-8
WITNESS_2_W31_ALT_PASS roots=31 pos=16 neg=15 deg=+1 axial=9 pairs=465 box_halfwidth=1e-7
ALL_SIX_ORDERINGS_DIAG_STURM_PASS count=6/6 partition=(3,3,3)
AXIAL_TRANSVERSE_DEGENERACY_PASS witness_lpar=7/3 witness_lperp=0 witness_det=0 ctrl_lpar=17/8 ctrl_lperp=1/8 ctrl_det=17/64
NEGATIVE_CONTROLS_PASS count=5/5 wall_exit=1 disk_perturb=1 box_perturb=1 parity_flip=1 axial_degen=1
TWO_PLANE_31_IMAGES_VERIFY_STATUS=PASS
```

## Summary of v1.0.2 Revisions

1. Corrected the axial root wording in the abstract, Remark 5, and Section 5 (Question 2) to distinguish simple real roots of the scalar axial equation $D(x)=0$ from nondegenerate images of the planar map $F$, added the exact transverse eigenvalue criterion $\lambda_\perp = 1 - a - b + \beta a b \ne 0$, and certified the exact degenerate axial witness ($\lambda_\parallel = 7/3$, $\lambda_\perp = 0$, $\det DF(0,0) = 0$) and nondegenerate control ($\lambda_\parallel = 17/8$, $\lambda_\perp = 1/8$, $\det DF(0,0) = 17/64$) in `verification/verify_two_plane_31_images.py` (with a fifth negative control).
2. Added full provenance for the $(2,2)$ complex upper bound $33$, citing the anonymous 1 October 2026 Zenodo preprint (`doi:10.5281/zenodo.23075650`) as first report alongside An (18 October 2026) and our transfer-matrix proofs.
3. Corrected the attribution of the multiplane product-bound question to Perry (2021, Concluding Remarks) while crediting Keeton, Lundberg, and Perry (2023, Theorem I.3) for the matching lower bound $\prod (5g_i - 5)$.
4. Updated the Besevic (2026) bibliography entry (full title, 30 November 2026, Theorems 1.1--1.2, Zenodo mirror `doi:10.5281/zenodo.24695259`), cited Theorem 1.2 for the $145$-image $(2,2,2)$ realization in Section 5, added the conditional priority statement relative to the $29$-image public record, and explicitly qualified the collinear maximum as nondegenerate and pole-free.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25340120
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
