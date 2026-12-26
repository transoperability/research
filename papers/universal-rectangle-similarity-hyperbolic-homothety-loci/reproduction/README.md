# Universal Rectangle Similarity, Hyperbolic Homothety Loci, and Anisotropic Orthotope Pedal Duals

**Identifier:** `SELF-24749587-H5` (Version `1.0.0`)
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
**Based on:** Assumption-Change Follow-Up (H5) to Concept DOI `10.5281/zenodo.24749587` (Baseline v1.0.1 `10.5281/zenodo.24981499`)
**External Release Status:** `EXTERNAL_RELEASE: HOLD`

## Summary
Relaxes the equal-half-width hypercube assumption $C_d=[-1,1]^d$ of H1--H4 to arbitrary anisotropic orthotopes $R(\mathbf{a})=\prod_{i=1}^d[-a_i,a_i]$ ($a_i>0$).
- **Theorem 1 & Corollary 2 ($d=2$):** For every rectangle $R(a,b)$ and every interior point $P=(x,y)$, $D_P^4(R(a,b))$ is a rectangle similar to $R(a,b)$ obeying $D_P^4(R(a,b))-P=\frac{(a^2-x^2)(b^2-y^2)}{Q_{a,b}(z)}(R(a,b)+P)$, with zero rotation iff $xy(x^2-y^2-(a^2-b^2))=0$ (coordinate axes or focal rectangular hyperbola).
- **Theorem 3 ($d\ge 2$):** $D_0^2(R(\mathbf{a}))$ is similar to $R(\mathbf{a})$ iff the sorted half-widths are log-palindromic ($a_{(i)}a_{(d+1-i)}=a_{(1)}a_{(d)}$), whereas $D_0^4(R(\mathbf{a}))=\frac{1}{S(\mathbf{a})T(\mathbf{a})}R(\mathbf{a})$ is always homothetic; under $P=(t,0,\dots,0)$, $D_P^2$ is an anisotropic $(d-1)$-orthotopic frustum and $D_P^4$ splits opposite edges in $d=3$ for $t\ne 0$.

## Verification
Run from the archive root:
```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25315749
