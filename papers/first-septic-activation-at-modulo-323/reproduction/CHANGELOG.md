# Changelog

## 1.0.1 — 2027-01-01
- Following a post-release review, added the complete converse proof to Theorem 3 for all $m \not\equiv 1 \pmod{3}$ ($m = 3a+2$, $m = 3a$ with $a \ge 1$, and $m = 0$), replaced former Open Questions 1 and 2 with a settled remark ($v_3(c_m) \ge 22$ for $m \ge 8$ giving $d \bmod 3^{22}$ / $y \bmod 3^{25}$ with $c_7 \equiv 8 \cdot 3^{19} \pmod{3^{21}}$ and $26 \cdot 3^{19} \pmod{3^{22}}$), kept Question 3 open, and formatted the exact verbatim `Use of AI tools.` paragraph immediately before References.
- Added a self-contained Definitions box in Section 1 covering the Hensel sequence `S_k`, `T_k`, `q_k = T_k / 54`, `Q(sigma)`, `y_k`, `d(sigma)`, `c_m`, `P_B(rB)`, `S_1`, `e_j(B)`, and the renamed repunit index `u_m = (3^m - 1)/2` (removing symbol collision with `t_7(k)`).
- Replaced the verification summary after Theorem 1 with a complete proof via the Catalan valuation bound `v_3(c_m) = 3m - 3 + v_3(C_{m-1}) >= 3m - 3`, the tail truncation bound `v_3(q_k) >= k - 4` for `k >= 24`, and `T_23 = 0 (mod 3^23)`.
- Closed Theorem 2 for `n = 0` and derived `b_{3r+s} == b_r b_s (mod 3)` directly from the Frobenius identity `B(sigma) = B(sigma^3)(1 + 2*sigma)` in `F_3[[sigma]]`.
- Promoted Open Question 3 to Theorem 3: `Q_3^m gamma^(1-2m)` vanishes on `k == 1 (mod 3)` for every `m == 1 (mod 3)` regardless of parity, verified for `m = 1, 4, 7, 10, 13` (`k <= 200`) with counterexamples for `m = 2, 3, 5`.
- Added Remark 1 establishing that the modulo-9 septic cancellation fails precisely at `k = 16` with residue `6 (mod 9)`.
- Expanded Section 3 with the full elementary symmetric polynomial expansion of `P_B(rB)` (`B^3 = 3^30`), verified `S_1 = 5811307335` (`v_3 = 19`), `v_3(e_2) = 9`, and direct block products at `r = 1, 2`.
- Clarified the scope of the activation modulus (`y mod 3^23`, equivalently `d mod 3^20`), defined `q_k == T_k / 54` in `Z/3^20 Z`, and added citations to Lucas (1878), Wolstenholme (1862), and Granville (1997).
- Upgraded `verification/verify_mod94143178827_septic.py` to 74/74 checks with fail-closed argument parsing (unknown flags exit 2) and three built-in negative-control flags (`--negative-drop-septic`, `--negative-flip-t22`, `--negative-wrong-m10`).
- Rebuilt PDF (`paper/main.pdf`, 5 pages A4, 0 errors/warnings/overfull/underfull) and updated README, RUN_RECORD, CITATION, and SHA256SUMS.

## 1.0.0 — 2026-12-19
- Initial archived release.

### Revision (post-release review, 2027-01-02)
- Removed the unproved/unchecked modulo-3^24 m=10 and m=11 witness sentence from the 'Settled remark' under Open Questions (p. 5) and clarified 'with the full series Q'.
- Aligned the preceding changelog bullet accordingly.
