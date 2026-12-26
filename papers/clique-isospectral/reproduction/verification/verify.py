"""Exact finite checks for the clique-minimizing obstructions."""
from itertools import combinations, product
from math import comb, prod


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def count_clique(matrix, vertices):
    size = len(matrix)

    def count_vectors(total, entries):
        if entries == 1:
            yield (total,)
            return
        for first in range(total + 1):
            for rest in count_vectors(total - first, entries - 1):
                yield (first, *rest)

    def orbit_weight(counts):
        remaining = vertices
        multinomial = 1
        for count in counts:
            multinomial *= comb(remaining, count)
            remaining -= count
        weight = prod(matrix[i][i] ** comb(counts[i], 2) for i in range(size))
        weight *= prod(matrix[i][j] ** (counts[i] * counts[j])
                       for i, j in combinations(range(size), 2))
        return multinomial * weight

    return sum(orbit_weight(counts) for counts in count_vectors(vertices, size))


def main():
    checks = 0
    for q, t in product((3, 5, 7), (-1, 0, 1, 2, 3)):
        p = tuple(i ^ 1 for i in range(q - 1)) + (q - 1,)
        matrix = [[1 + t * (p[i] == j) for j in range(q)] for i in range(q)]
        r = q + t
        z = count_clique(matrix, 4)
        direct = sum(prod(matrix[x[i]][x[j]] for i, j in combinations(range(4), 2))
                     for x in product(range(q), repeat=4))
        require(z == direct, "K4 independent enumeration mismatch")
        difference = (q - 1) * t**4 * (3*q*q + 6*q*t + (q+1)*t*t)
        require(q*q*z - r**6 == difference, "star identity mismatch")
        require((difference > 0) == (t != 0), "constant matrix control mismatch")
        checks += 1

    first = [[3, 6, 6, 12], [6, 3, 12, 6], [6, 12, 3, 6], [12, 6, 6, 3]]
    second = [[9, 6, 6, 6], [6, 1, 10, 10], [6, 10, 1, 10], [6, 10, 10, 1]]
    eigenvectors = (
        (first, ((1, 1, 1, 1), (1, -1, -1, 1), (1, 1, -1, -1), (1, -1, 1, -1))),
        (second, ((1, 1, 1, 1), (3, -1, -1, -1), (0, 1, -1, 0), (0, 1, 1, -2))),
    )
    eigenvalues = (27, 3, -9, -9)
    for matrix, vectors in eigenvectors:
        require(all(sum(a*b for a, b in zip(u, v)) == 0
                    for u, v in combinations(vectors, 2)), "invalid basis")
        for eigenvalue, vector in zip(eigenvalues, vectors):
            require(vector != (0, 0, 0, 0), "zero eigenvector")
            require(all(sum(a*b for a, b in zip(row, vector)) == eigenvalue*x
                        for row, x in zip(matrix, vector)), "eigenvalue mismatch")
    k10 = count_clique(second, 10)
    require(k10 == 23074949559766724749538664818361191884506348, "K10 weight")
    require(k10 * 4**35 > 27**45, "9-leaf star should fail")
    require(4**5 > 4 * 3**5, "10-leaf star single-term certificate")
    # An incorrect zero-weight interaction moves this matrix away from the stated spectrum.
    altered = [row[:] for row in second]
    altered[0][1] = altered[1][0] = 0
    require(sum(altered[0]) != eigenvalues[0], "row-sum mutation should be rejected")
    print(f"ISOSPECTRAL_CLIQUE_CHECKS_PASS models={checks} isospectral=2 negative_controls=4")



from collections import Counter

def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))

def check_graphs():
    A=((1,2),(2,1))
    P=[[3*A[i//2][j//2]*A[i%2][j%2] for j in range(4)] for i in range(4)]
    M=[[9,6,6,6],[6,1,10,10],[6,10,1,10],[6,10,10,1]]
    def z(H,E,n):
        return sum(prod(H[c[i]][c[j]] for i,j in E) for c in product(range(4),repeat=n))
    diff=Counter()
    ng=0
    for n in range(1,5):
        edges=list(combinations(range(n),2))
        for m in range(len(edges)+1):
            for E in combinations(edges,m):
                ng+=1
                p,q=z(P,E,n),z(M,E,n)
                if p!=q:diff[n,m,p,q]+=1
    
    check(ng,75); check(diff,{(4,5,3158028,3116556):6,(4,6,19131876,17375796):1})
    for G in [P,M]:
        check([sum(row) for row in G],[27]*4)
        v=sum(G[i][j]*sum(G[i][k]*G[k][j] for k in range(4))**2 for i,j in product(range(4),repeat=2))
        check(v,z(G,edges[:-1],4))
        print("Diamond count", v)
    
    print("75 labelled graphs, six diamonds and one complete graph distinguished")

if __name__ == "__main__":
    main()
    check_graphs()
