# Original Paper & Primary Sources

- **Primary target paper**: Patricio Asenjo, Sergio Cavero, Mauricio Soto-Gomez, and Christopher Thraves Caro, *T-Robinson Spaces: Structure, Recognition, and Applications to Real Data*, `arXiv:2608.21248v1` [cs.DM], 21 Aug 2026.
- **Specific open problem resolved**: **Section 8 Open Problem 1** & **Theorem 3** (§5, "Recognition"):
  - Asenjo et al. recognize `T`-Robinson spaces in **`O(K n^2)`** time by enumerating all `K` minimum spanning trees of `(X, D)` (which can be exponential in `n`), citing prior hypertree recognition (`Brucker [8]`, 2005) at **`O(n^5)`** time (`O(n^3 |E|)`).
  - Section 8 explicitly asks whether MST enumeration can be eliminated and `T`-Robinson recognition performed more efficiently.
- **Our Resolution (`O(n^3)` Time, `O(n^2)` Space, `0` MST Enumeration)**:
  - Using the exact ball-intersection edge weight `W_D(u, v) = sum_{x in X} (m_x + 1 - max(rank_x(u), rank_x(v)))` and `Target(D) = sum_{x in X} sum_j (|B_{d_{x,j}}(x)| - 1)`, we prove directly from `Definition 1` that `(X, D)` is `T`-Robinson iff a Maximum Weight Spanning Tree `T*` of `(X, W_D)` achieves `W_D(T*) = Target(D)` (and any such `T*` is a compatible tree).
  - Eliminates `K` completely (exponential -> `O(n^3)`) and improves Brucker's `O(n^5)` by `n^2` (`O(n^5) -> O(n^3)`), matching Préa's `O(n^3)` complexity for the strict subclass of Strong `T`-Robinson spaces across ALL `T`-Robinson spaces.
- **Historical / Archaeological Seriation Foundation (`HISTORIA`)**:
  - W. S. Robinson (1951), *A method for chronologically ordering archaeological deposits*, American Antiquity 16(4); D. G. Kendall (1969, 1971); F. Brucker (2005), *Discrete Applied Mathematics* 147, 3–26; A. Brandstädt, F. Dragan, V. Chepoi, V. Voloshin (1998), *SIAM J. Discrete Math.* 11, 437–455.
