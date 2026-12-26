# Changelog

## 1.0.1 (2026-12-25)
- Added Section 1 (Setup and Definitions) defining $\sigma$, $S_k$, $y(\sigma)$, $\gamma(\sigma)$, $Q(\sigma)$, $d_k$, Catalan numbers $C_n$, $v_3$, $u_{81}/u_3$, $P_0, S_1, e_2, e_3$, $d_{80}$, $k_1(m), k_2(m)$, pentacosic/hexacosic naming, and citing companion records ($3^{60}, 3^{62}, 3^{64}, 3^{69}$) together with Graham--Knuth--Patashnik, Zhao (2008), and Rosen (2013).
- Defined the Table 2 column header $v_3$ as the tower-level index $m+12$ ($= v_3(y_{k_1(m)}) = v_3(y_{k_2(m)})$ for $62 \le m \le 68$, one less than $v_3(y_{k_1(m)} - y_{k_2(m)}) = m+13$ for $62 \le m \le 67$).
- Clarified all three occurrences of "mod-3 split" as exponent-residue counts for $k \bmod 3 = 0,1,2$.
- Justified finite $Q_3/Q_{81}$ truncation via $v_3(q_k) \ge k - 4$ on $[2, 120]$ and explicitly scoped the $B = 3^{17}$ fast-engine base-block and tower values as conditional on omitted degree-$t \ge 4$ shift terms (recording $v_3(B S_1) = 50$ and $B^3 e_3 \equiv 0 \pmod{3^{83}}$).
- Removed `import math` from the verifier (pure-integer `catalan`), added strict CLI (`--skip-b`, `--negative`, `--mutate {1,2,3}`, unknown arguments exit `2`), and expanded the suite to `97` checks (`passed=97 failed=0`).
- Updated `paper/generate_fig.py` to compute support and valuation sets directly from the verification module instead of hardcoding constants.
- Refined Figure 1 caption, Theorem 1 certification scope, metadata keywords (adding MSC codes), and expanded Open Questions to four items.

## 1.0.0 (2026-12-21)
- Initial release opening the hexacosic ($m=26$) window modulo $3^{81}$ (defect modulus $3^{78}$).
- Certified $Q_3(\sigma)^{26} \bmod 3$ ($41/53$ on $[52,104]$, 12 period-4 gaps around $[76,80]$).
- Certified $Q_{81}(\sigma)^{25} \bmod 81$ ($53/54$ on $[50,103]$, recovering $k=60,90$, single gap $\{73\}$).
- Verified $B = 3^{17}$ engine with zero quadratic shift defect modulo both $3^{82}$ and $3^{83}$.
- Added base block $m = 122$ ($d_{80}=(0,1,0)$) and twin repunit tower $62 \le m \le 69$ modulo $3^{81}$ (new equality at $m=68$: $2\cdot 3^{80}$).
