from itertools import product


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def reduce_monomial(m, s):
    n = 2*m
    coefficients = [0] * max(n, s+1)
    coefficients[s] = 1
    for degree in range(s, n-1, -1):
        value = coefficients[degree]
        coefficients[degree-m] += value
        coefficients[degree-n] -= value
    return [(i,s) for i,s in enumerate(coefficients[:n]) if s]


def compute(m, alpha, beta):
    n = 2*m
    cov = [[0]*n for _ in range(n)]
    terms = [reduce_monomial(m,s) for s in range(2*n-1)]
    for i,j in product(range(n), repeat=2):
        for (k,x),(l,y) in product(terms[i+j],repeat=2):
            cov[k][l] += x*y*alpha[i]*beta[j]
    return cov


tests = 0
for m in range(1, 21):
    n = 2*m
    for example in range(4):
        alpha = [1 if not example else (i*i+3*example)%11 for i in range(n)]
        beta = [1 if not example else (i+example)**2%13 for i in range(n)]
        cov = compute(m,alpha,beta)
        q = [0]*(4*m)
        for i,j in product(range(n),repeat=2):
            q[i+j] += alpha[i]*beta[j]
        model = [[0]*n for _ in range(n)]
        for k in range(m):
            shared = q[2*m+k]
            model[k][k] = q[k]+shared+q[3*m+k]
            model[m+k][m+k] = q[m+k]+shared
            model[k][m+k] = model[m+k][k] = -shared
            if not example:
                require((cov[k][k],cov[m+k][m+k],cov[k][m+k]) ==
                        (3*m-1-k,3*m,-(2*m-1-k)), "unit profile")
        require(cov == model, "covariance blocks")
        tests += n*n
require(compute(1,[1,1],[1,1])[0][1] == -1, "shared-product sign control")
require(compute(2,[0,0,0,0],[1,2,3,4]) == [[0]*4 for _ in range(4)], "zero-variance control")
print(f"TRINOMIAL_VARIANCES_PASS profiles=80 entries={tests} controls=2/2")
