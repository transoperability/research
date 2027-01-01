# Changelog

*Rule: Record version DOI statements strictly from the actual shipped bytes (page 1, `README.md`, `CITATION.cff`), never from pre-deposit draft wording.*

## 1.0.6 (January 2, 2027)

- **Changelog & metadata accuracy**: Corrected the v1.0.5 changelog line to reflect that the deposited v1.0.5 archive printed `10.5281/zenodo.25773911` on page 1, in `README.md`, and in `CITATION.cff`. For v1.0.6, omitted the unminted own-version DOI, moved v1.0.5 (`10.5281/zenodo.25773911`) into previous versions, updated the cover date to `January 2, 2027`, and removed the trailing slash on `https://www.transoperability.com` in `\href` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- **Abstract (hierarchy inequality)**: Replaced `strict three-way effective-core hierarchy $k - 1 < \lfloor k^2/4\rfloor < \binom{k}{2}$ (left strict for $k \ge 4$, right strict for $k \ge 3$)` with `three-way effective-core hierarchy $k - 1 \le \lfloor k^2/4\rfloor < \binom{k}{2}$ (left strict for $k \ge 4$ with equality at $k=3$, right strict for $k \ge 3$)` to match equation (13).
- **Theorem 4 closing paragraph (core-one multi-sunflower suboptimality, post-release review)**: Defined the shared-petal core-one multi-sunflower explicitly (hubs $h_1,\dots,h_s$, $s$ as in Theorem 3 with $c^*=1, b^*=k-1$; blocks $D_1,\dots,D_m$ of size $k-1$, disjoint except possibly the last; channels $\{h_i\}\cup D_j$; remaining $<m$ channels as $\{h_1\}\cup D'_j$ with pairwise disjoint non-hub $(k-1)$-sets $D'_j$ distinct from all $D_\ell$), with residual induced subgraph maximum degree at most $3(k-2)$, exact scale conditions $s=o(d_0)$ and $r_G s=o(1)$, and the matching lower bound from $K_{s,q-s}$ via Theorem 3 ($c^*=1, b^*=k-1$), giving $\Theta \ge q / (W(q^2/((k-1)t)) + o(1))$.
- **Build & verification**: Compiled `paper/main.pdf` with `pdflatex` (8 pp. A4, 148,991 B, SHA-256 `b0ec1782ea0b632bf67a0418fbba8bad3840e5aea7fbe627b13ded79444fa47d`) from `paper/main.tex` (33,881 B, SHA-256 `b3c2d6ac76e5e2d3289a55c52764f37c89847df214a3df6629a384925c8374f5`). All verifiers re-run cleanly (`TOTAL_FNV1A_64=9ade8f994151ab94`, `SUMMARY A=6 B=1 C=18`, `ip.py` formula mismatches: 0).

## 1.0.5 (December 30, 2026)

- **Changelog & metadata accuracy**: Corrected the v1.0.4 changelog line to reflect that the deposited v1.0.4 archive printed `10.5281/zenodo.25736085` on page 1, in `README.md`, and in `CITATION.cff`. For v1.0.5, printed the version DOI (`10.5281/zenodo.25773911`) on page 1, in `README.md`, and in `CITATION.cff`, and moved v1.0.4 (`10.5281/zenodo.25736085`) into Previous versions, updated cover date to `December 30, 2026`, and removed the trailing slash on `https://www.transoperability.com`.
- **Theorem 4 (BBBC blocks & proxy contrast)**: Listed the explicit `q=20` BBBC blocks (core `{0,1}`, `{2,3}`; residual `{4,5,6}`, `{7,8,9}`, `{10,11,12}`, `{13,14,15}`, `{16,17,18}`, `{17,18,19}`), added the expanded polynomial `1 - 20z + 107z^2 - 336z^3 + 567z^4 - 432z^5 + 81z^6`, and noted `Theta(K_{4,16}) ~= 12.918 < 13`.
- **Theorem 2 (padding distinctness)**: Clarified that padding uses `k`-subsets distinct from each other and from the `sm` channels above, and that padding only adds edges so the lower bound is preserved.
- **Theorem 3 closing paragraph (core-one multi-sunflower suboptimality)**: Added the short proof via Steps 3--5 of Theorem 1 with hub vertices `U`, showing a constant additive gap `ln(floor(k^2/4)/(k-1)) + o(1) > 0` in the Lambert-`W` denominator (capacity ratio still tending to `1`).
- **Build & verification**: Compiled `paper/main.pdf` (8 pp. A4, 148,352 B, SHA-256 `c94e36498b3fa47d09e5452e5d4f867ad884a0bda099b333ed9d414db499f0cc`) from `paper/main.tex` (33,347 B, SHA-256 `fd74cbccc683e1e27e9ff683c1d709d43d3a7b77883429fd071d20888b735bbf`).

## 1.0.4 (December 29, 2026)

- **Changelog & metadata accuracy**: Corrected the v1.0.3 changelog record to match the deposited v1.0.3 file (which printed the v1.0.3 version DOI on page 1 and in `README.md`, listing v1.0.2 as a previous version). Updated cover date to `December 29, 2026`, removed the trailing slash from the author URL, printed the v1.0.4 version DOI (`10.5281/zenodo.25736085`) on page 1, in `README.md`, and in `CITATION.cff`, and moved v1.0.3 (`10.5281/zenodo.25695632`) into Previous versions.
- **Parallel note citation & numerical roots**: Added bibliographic entry `\cite{Parallel2026}` for the December 26, 2026 parallel note (`coloring_profile_intermediate_alphabet_cut_law`, AFTD Platform) in Section 1. Added high-precision numerical roots alongside the $q=20$ brackets in Theorem 4 ($\mu(z)$ gives $z \approx 0.081743118859344$, $\Theta \approx 12.2334456276461$; the BBBC polynomial gives $z \approx 0.0724096126638222$, $\Theta \approx 13.81032107771$, ratio $\approx 1.129$).
- **Editorial & mathematical clarity**: Tightened the Abstract phrasing for the dense IPBD parameters, changed the left inequality in `eq:hierarchy` from strict `<` to `\le` (reflecting equality at $k=3$), defined multi-sunflowers and explained the $k-1$ crossing-edge bound immediately after Theorem 3, and replaced internal revision wording in Section 6 (Reproducibility) with a direct scope statement for `thm12_protein_q20_k5_t12_separation`.

## 1.0.3 (December 28, 2026)

- **Completed 12-channel explicit core-one family (Theorem 4 & Suite B)**: Replaced "(padded arbitrarily)" and the unpadded 10-channel polynomial values ($-13/3888$, $14330/371293$) with the explicit completed 12-channel family using padding channels $\{0,1,2,3,4\}$ and $\{0,1,6,7,8\}$, which add only the single edge $\{0,1\}$. Its exact independence polynomial is $\mu(z) = 1 - 20z + 124z^2 - 400z^3 + 576z^4 - 256z^5$, giving $\mu(1/12) = -5/486 < 0 < 12133/371293 = \mu(1/13)$ with all degree-5 Bernstein coefficients on $[0, 1/13]$ strictly positive ($1$, $9/13$, $387/845$, $3063/10985$, $20089/142805$, $12133/371293$), certifying $12 < \Theta(\mathcal{F}_{\mathrm{core1}}^{\mathrm{explicit}}) < 13$. Also noted the arbitrary-padding counterexample ($\{2,6,10,14,18\}$, $\{3,7,11,15,18\}$ giving $\mu(1/13) = -8230/371293 < 0$).
- **Verifier updates**: Updated `core1_explicit_mu_num(denom)` in both the Python and ISO C99 verifiers to subtract the $\{0,1\}$ edge term ($d^3$), added exact Bernstein positivity checks in Python, updated the FNV-1a checksum to `9ade8f994151ab94`, and added negative control `NEG4` (rejecting $\Theta > 13$ for the completed 12-channel family).
- **Theorem 2 domain & scope notes**: Tightened the hypothesis in Theorem 2 from $t \ge 1$ to $1 \le t \le \binom{q}{k}$. Clarified in Section 1 that this record's first version appeared on December 23, 2026 alongside a separate parallel note dated December 26, 2026. Narrowed the docstring of `thm12_protein_q20_k5_t12_separation` in the Lean 4 file to proxy inequalities only.
- **Metadata & changelog accuracy**: Corrected the v1.0.2 changelog note regarding the version DOI, printed the v1.0.3 version DOI on page 1 and in `README.md` (listing v1.0.2 as a previous version), removed the trailing slash from the author URL, and updated the cover date to `December 28, 2026`.

## 1.0.2 (December 27, 2026)

- **Suite B explicit core-one certification**: Added exact integer enumeration `core1_explicit_mu_num(denom)` to both `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py` and the ISO C99 verifier, directly certifying $\mu_G(1/12) = -13/3888 < 0 < 14330/371293 = \mu_G(1/13)$ for the explicit core-one family ($q=20, k=5, t=12$). Renamed the Suite B token from `CORE1_LT=12` to `PROXY_LT=12 CORE1_EXPLICIT_12_13=1`, folded both numerators into the FNV-1a checksum (`6e92f40471ae3a08`), and added strict unknown-argument rejection (exit status 2).
- **Keyword alignment**: Aligned `pdfkeywords`, visible `Keywords:` line, `README.md`, and `CITATION.cff` with topic keywords first followed by `B2AGI, Transoperability, Theory of Transoperability, ToT`. Corrected the v1.0.1 changelog note regarding PDF keywords.
- **Formatting and metadata**: Switched paper size to A4, standardized the four-line author signature (`.com`-only, ORCID above URL, no trailing slash), updated the cover date to `December 27, 2026`, printed the version DOI on page 1 and in `CITATION.cff`, alongside the Concept DOI and previous-version DOIs, added `license: CC-BY-4.0` to `CITATION.cff`, replaced line-breaking URL macros with plain monospace formatting so `pdftotext` preserves full filenames, and flattened the archive layout with a single root-relative `SHA256SUMS`.
- **Clarity improvements**: Added a one-line justification for $s = r_G$ in Theorem 1 Step 3, explained the shared threshold $\theta_{\mathrm{sep}}$ in the last two columns of Table 1, and stated the exact execution status of the C99 verifier (re-compiled and re-run) and Lean 4 formalization (unchanged from v1.0.1, not re-executed).

## 1.0.1 (December 25, 2026)

- Clarified that Suite A's leftmost bound certifies the complete-bipartite proxy $\Theta(K_{r_{\mathrm{core1}}, q-r_{\mathrm{core1}}})$, not a core-one family; corrected the $q=20, k=5, t=12$ finite separation to $12 < \Theta(\mathcal{F}_{\mathrm{core1}}^{\mathrm{explicit}}) < 13 < \Theta(\mathcal{F}_{\mathrm{BBBC}}) < 14$ using the explicit residual-edge counterexample ($\mu_G(1/12) = -13/3888 < 0 < 14330/371293 = \mu_G(1/13)$).
- Added the $t$ column and verifier parameters ($d_0$, $y$) to Table 1, and updated proxy wording in verifier/Lean comments.
- Replaced the Step 3 monotonicity step in Theorem 1 with the exact $z' = \min(z, r_G)$ evaluation argument and cited monotonicity of capacity under edge addition in Theorem 2.
- Added explicit $r$ asymptotic derivation, $\delta$ choice, padding, and covering conditions in Theorem 2, plus the one-line derivation of the error term in Theorem 3.
- Corrected the BCWY citation to Section I, added bibliographic entries for Scott--Sokal (2005) and Gubarev (2018), added Theorem 8/11 scope details from `arXiv:2612.29650v1`, clarified Lean 4 formalization scope, and removed the stray duplicate DOI line under the title.
- Standardized author header URLs and `Acknowledgments.` heading (PDF keywords retained house terms alongside topical terms).

## 1.0.0 (December 23, 2026)

Initial release resolving the intermediate-alphabet regime ($\sqrt{t} = o(q)$, $q = o(t)$) for coloring channel sequences (Yu, Ge, and Schwartz, `arXiv:2612.29650v1`, Section VI; Bariffi, Cohen, Wachter-Zeh, and Yaakobi, `arXiv:2612.27023v1`, Section I):

- Bipartite cut-deletion upper bound (Theorem 1, finite and asymptotic forms).
- Balanced bipartite block covering (BBBC) construction matching the upper bound up to $o(1)$ in the Lambert-$W$ denominator (Theorems 2 and 3), yielding the three-way effective-core hierarchy $k - 1 < \lfloor k^2/4 \rfloor < \binom{k}{2}$.
- Zero-float integer fixed-point certificates (Theorem 4): Suite A (6 finite instances, $q \in \{10^6, 10^7, 10^8\}, k \in \{4,6\}$) and Suite B ($q=20, k=5, t=12$ protein alphabet).
- Uses printed theorem numbers from `arXiv:2612.29650v1`: Theorem 7 (quasi-clique bound) and Theorem 10 (IPBD construction).
