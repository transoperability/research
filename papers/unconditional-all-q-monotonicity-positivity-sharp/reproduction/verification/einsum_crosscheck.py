# Direct einsum cross-check: Renyi multi-entropy replica sum from Jansma eq.(1)-(3), direct einsum contraction
import numpy as np, itertools, string
L=string.ascii_letters
def Z(psi,n):
    q=psi.ndim; cps=list(itertools.product(range(n),repeat=q-1)); idx={}
    def lab(k,x):
        if (k,x) not in idx: idx[(k,x)]=L[len(idx)]
        return idx[(k,x)]
    kets=[];bras=[]
    for x in cps:
        kets.append(''.join(lab(k,x) for k in range(q)))
        # bra copy x pairs with ket copy x+g_k for party k (g_q=0)
        bras.append(''.join(lab(k, tuple((x[j]+(1 if j==k else 0))%n for j in range(q-1)) if k<q-1 else x) for k in range(q)))
    ops=[psi]*len(cps)+[psi.conj()]*len(cps)
    return np.einsum(','.join(kets+bras)+'->',*ops,optimize="optimal" if len(cps)<=4 else "greedy").real
def S(psi,n):
    q=psi.ndim; N=n**(q-1); nrm=np.vdot(psi,psi).real
    return np.log(Z(psi,n)/nrm**N)/((1-n)*n**(q-2))
rng=np.random.default_rng(7); worst=1e9
for q,d in ((3,2),(3,3)):  # q=4 greedy einsum does not terminate in reasonable time; see exact verifiers
    for t in range(8 if q==3 else 2):
        dims=(d,)*q; psi=rng.normal(size=dims)+1j*rng.normal(size=dims)
        if t%5==0: psi[...,1:]=0 if q==3 else psi[...,1:]   # some degenerate cases
        merged=psi.reshape(dims[:-2]+(d*d,))
        gap=S(psi,2)-S(merged,2); worst=min(worst,gap)
    print('q',q,'d',d,'min S2(fine)-S2(merged) over random+degenerate states:',round(worst,6)); worst=1e9
# Bell on CD: gap should equal log 2
b=np.zeros((2,2,2),complex); b[0,0,0]=b[0,1,1]=1
print('Bell on CD gap',S(b,2)-S(b.reshape(2,4),2),'log2',np.log(2))
