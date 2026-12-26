# Changelog

## 1.0.0 — 2026-12-19
- Refuted the uniform bound `v_3(y_{3m+1}) <= 15` simultaneously on both excess-5 branches at the repunit index `t = 40 = (1111)_3`:
  - `d_3 = 1, q' = 3,286, k = 7,186,849`: `y_k == 0 (mod 43,046,721)` (`v_3 >= 16`).
  - `d_3 = 2, s = 9t+5, q' = 9,874, k = 21,594,805`: `y_k == 0 (mod 43,046,721)` (`v_3 >= 16`).
- Explained the `Q_3^5 (mod 3)` residue omissions `{5, 7}` mod 9 via Frobenius factorization `Q_3^5 = Q_3^3 * Q_3^2` (`deg 14: 1*1 + 2*1 = 3 == 0`; `deg 16: 2*2 + 2*1 = 6 == 0`) and classified `Q_3^p (mod 9)` for `1 <= p <= 9`.
- Packaged 2-page A4 preprint PDF, vector figure, and standalone read-only `20/20 PASS` verifier with 3/3 adversarial mutations caught.
