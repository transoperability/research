# Reproduction archive

Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT

## Replay

Verify checksums from the extracted archive root with `sha256sum -c SHA256SUMS`, then run the commands below in Python 3.9 or later.

**Finite quandle counts**

~~~sh
cd verification/finite && python3 -I -B verify_v11_quandle_abelian_semisimple.py
~~~

**Factor exchanges**

~~~sh
cd verification/finite && python3 -I -B verify_v11_addendum01_stamp_fixes.py
~~~

**Simple-group selectors (`A_5`, `PSL(2,7)`, `A_6`)**

~~~sh
cd verification/finite && python3 -I -B verify_v12_simple_selectors.py
~~~

**Infinite `PSL(2,p)` family & `PSL(2,8)` selectors**

~~~sh
cd verification/finite && python3 -I -B verify_v13_psl_family.py
python3 -I -B verify_v14_all_psl2q.py
python3 -I -B verify_v15_almost_simple_psl2q.py
~~~

**Independent finite computation**

~~~sh
cd verification/algebra && python3 -I -B verify_crosscheck.py
~~~

**Lean kernel**

~~~sh
cd verification/algebra && lean -DwarningAsError=true MilitaruV11QuandleAlgebra.lean && echo LEAN_RC0_NO_SORRY
~~~

Checked with Python 3.11.2 (CPython); the archive requires Python 3.9 or later.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614535

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618349
