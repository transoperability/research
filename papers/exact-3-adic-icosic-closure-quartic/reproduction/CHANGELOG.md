# Changelog

## 1.0.1 (2026-12-24)
- Added explicit quartic polynomial, Hensel factorization, uniqueness rationale (`4` is a 3-adic unit), `T_k`/`q_k` domains, and companion-layer citation for benchmark indices `k_1(m), k_2(m)`.
- Reconciled the `B = 3^13` ceiling exponent: single-block product agrees modulo `3^65` (`P_B^direct - P_B^quad ≡ 2*3^65 mod 3^67`), while `h = 64` is the final exact target modulus for the full evaluator across indices with `v_3(2k - 1) = 1` (`k = 119, 368`), which require working modulus `3^65` (`h = 65` requires `3^66`).
- Added proof/check-name list for Proposition 2, scoped Rosen (2013) as `p >= 5` background only, removed uncited Knuth/Stanley entries, and cited companion layers (`doi:10.5281/zenodo.25541856`, `doi:10.5281/zenodo.25541641`).
- Proved `T_k ≡ 0 (mod 3^64)` for all `k >= 64` via `s_k in Z_3` (`k >= 65`) and explicit `v_3(s_64) = 1` (`k = 64`).
- Updated verifier with exact degree-9 sub-block polynomial optimization at `b = 3^7` (`80/80` checks in ~2.1 s), partial stage tokens, and strict `--negative` / `--mutate {1,2,3}` / `--skip-b` CLI (unknown args exit `2`).
- Updated Open Question 1 to incorporate `c_21 ≡ 25 * 3^61 (mod 3^64)` and reformatted Open Questions into the 4-part structure.
- Added `Q_27` coefficient derivation (`q_2..q_5 mod 27`, `q_k ≡ 0 mod 27` for `k >= 6`), unified `-v_3(20)` in Legendre formula for `C_19`, and juxtaposed `Q_27^20` `(25, 13, 4)` vs. residual `(42, 23, 12)` valuation distributions.
- Updated `pdfkeywords`, author URLs (`.com` and `.org`), and Page 1 `Version 1.0.1 · December 24, 2026`.

## 1.0.0 (2026-12-21)
- Initial complete release establishing exact 3-adic icosic closure modulo $3^{64} = 3433683820292512484657849089281$ ($0/120$ mismatches for $m \le 20$, $77/120$ when $m = 20$ is omitted).
- Resolved $Q_{27}(\sigma)^{20} \bmod 27$ ($42$ nonzero terms on $40 \le k \le 82$, single interior zero at $k = 48$).
- Certified the exact ceiling of quadratic block shifting at $B = 3^{13}$ ($B S_1 - B^2 e_2 \equiv 11 \cdot 3^{64} \pmod{3^{67}}$, $P_B^{\mathrm{direct}} - P_B^{\mathrm{quad}} \equiv 2 \cdot 3^{65} \pmod{3^{67}}$).
- Lifted base block $m = 122$ ($y_{366}, y_{367}, y_{368}$) and tracked the twin repunit tower for $49 \le m \le 52$.
- Added standalone exact verifier with explicit Catalan valuation checks (`v3_C19 = 1`, `v3_C20 = 1`; $72/72$ checks passing).
