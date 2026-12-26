# Sharp Excess-3 Threshold, Base-3 Characterization, and Exact Mod-81 Sign Law for the Odd-Cycle Luce-Mixture Laurent Tower

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
- **Web:** `transoperability.com` · `transoperability.org`
- **Version:** `1.0.0` (26 December 2026)
- **Prior Literature:** Elchin Suleymanov (2026), *Generic Identification of Finite Luce Mixtures from Menu Variation*, `arXiv:2612.24954v1` (`https://arxiv.org/abs/2612.24954v1`).

## Summary

Resolving the exact boundary left open by our mod-81 refutation of the all-order Kummer law, this note proves unconditionally that *zero* excess-3 cancellations ever occur:

- **Lemma 1 (Base-3 characterization):** For integers `m, t >= 1`, `v_3(binom(2m, m)) = t` and `b_{m-1} != 0 (mod 3)` iff `m = 3^(t+1) q' + (3^t + 1)/2` with all base-3 digits of `q'` in `{0, 1}`.
- **Lemma 2 (Wilson factorial-unit law):** For every `m = 81 q' + 14` with `q' in {0, 1}_3^*`, `binom(2m, m) / 3^3 == -binom(2q', q') == b_{m-1} (mod 3)`.
- **Theorem 3 (Sharp excess-3 threshold):** For every `m` with `v_3(binom(2m, m)) = 3` and `b_{m-1} != 0 (mod 3)`, `(y_{3m}, y_{3m+1}, y_{3m+2})/27 == (-b_{m-1}, b_{m-1}, -b_{m-1}) (mod 3)`. Hence `v_3(y_k) = v_3(binom(2*floor(k/3), floor(k/3)))` holds unconditionally for *every* `k >= 0` with excess `<= 3`. Combined with the counterexample at `m = 41` (`k = 123`), `e = 3` is the exact sharp threshold.

## Reproduction

```bash
python3 verification/verify_exc3_threshold.py
```

Expected: `rc=0`, `stderr=0B`, `CHECKS_PASSED: 314/314`, stdout SHA-256 `d0d64ebb31ebdbc2a205bbed50f23873e9c61197a420739d884001f950eda628`.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Note: `verify_exc3_threshold.py` assumes equation (1) (imported from our earlier mod-81 note) and does not re-derive `y(sigma)` from the defining curve.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643880
