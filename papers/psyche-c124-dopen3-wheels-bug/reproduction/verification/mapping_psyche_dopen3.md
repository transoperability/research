# Mapping: PSYCHE this check (`PsycheDopen3Soundness.lean` <-> Claims `C1`, `C2`)

STATUS: COMPLETE

## Claim `C1` Mapping (`GRADE: FORMALIZED`, `type: existence`)
- **`three_cone_crossing_left` (`PsycheDopen3Soundness.lean`)**: Formalizes over arbitrary `Int`-scaled planar coordinates (`eps > 0`, `x3 < x6 < x5`, `yL <= yR <= 0`, strict slope separation `(xL - x6)*(eps - yR) < (xR - x6)*(eps - yL)`) that the exact witness `w_num = q * qR + p * (x3, eps)` satisfies `p > 0`, `q > 0`, `den = p + q > 0`, exact collinearity `(wx - x6*den)*(eps - yL) = (xL - x6)*(eps*den - wy)`, and strict interval bounds `yL*den < wy`, `yR*den < wy < eps*den`. Zero `sorryAx`, axioms `[propext, Quot.sound]`.
- **`three_cone_crossing_right` (`PsycheDopen3Soundness.lean`)**: Formalizes symmetric Case 2 (`yR <= yL`) by reflection `x -> -x`. Axioms `[propext, Quot.sound]`.
- **`c124_restricts_to_c4_sub` (`PsycheDopen3Soundness.lean`)**: Machine-checked (`decide`) proof that restricting `C_{24}+{124}` (`c124Masks`) onto `{1, 3, 5, 6}` yields `C_4^{sub}` (`c4SubExpected`). Axioms `[propext]`.
- **`farkas_dot_contradiction` (`PsycheDopen3Soundness.lean`)**: Proves integer Farkas dual soundness used by `verify_psyche_dopen3.py` to check all `240` Farkas leaves of `C24+124_3D` and all `41` Farkas leaves of `C4_sub_3D` plus the `22` `FiveFac` `3-sunflower + disjoint transversal` witnesses in `psyche_dopen3_wheels_certs.json.gz`.

## Claim `C2` Mapping (`GRADE: FORMALIZED`, `type: existence`)
- **`wire_wheel_distinct_spokes` (`PsycheDopen3Soundness.lean`)**: Formalizes Lemma 4.9 (`lem:wire-wheel-spokes` of `arXiv:2108.04995`): whenever `s1 ++ tau` is in `Delta(C)`, `Tk(s1 ++ s2) \subseteq Tk(s1 ++ s2 ++ s3)`, and `s1 ++ s2 ++ s3 ++ tau` is not in `Delta(C)`, the spoke tips `(s1 \ tau)` and `(s2 \ tau)` are necessarily distinct. Axioms `[propext, Quot.sound]`.
- **`verify_psyche_dopen3.py`**: Independently checks under `/usr/bin/python3 -I -B -O` that all **31** previously unknown table entries (`2 FiveFac + 9 SixFac + 14 SevenFac + 6 Pure2D`) satisfy every clause of Definition 4.8 (`P(i)`, `P(ii)`, `tau not in C`, `Lk(tau)` 1D connected tree, size-1 spoke tips, unique tree path containing `s2 \ tau`) plus 4 adversarial NEGCTRL rejections.

The previous mapping's locators Lemma 4.3 and Definition 4.4 refer, respectively, to Lemma 4.9 and Definition 4.8 in the cited version v2. The 31 table entries give 26 codes up to permutation of the neuron labels.

## Note on Claim `C3`
- Full $\mathbb{R}^2$ non-realizability over arbitrary open convex sets uses continuous Hahn–Banach separation, $B(0,R)$ compactness, and the Accessibility Lemma proved in `certificates/REPORT.md` (reducing via `three_cone_crossing_left`/`right`); accordingly `C3` is honestly declared `REPORTED` (backed by `certificates/REPORT.md` and `C1`).
