"""Independent audit of a black-peg lower certificate. Python+NumPy, no solver imports."""
from itertools import product
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
N=5**6
D=np.array([[(q//5**j)%5 for j in range(6)] for q in range(N)],dtype=np.uint8)
rec=defaultdict(dict); ends=set()
def pair(x):return tuple(map(int,x.split(':')))
for line in Path('lower.trace').read_text().splitlines():
    left,right=line.split('|'); h=tuple(map(pair,left.split())); right=right.strip()
    if right=='END':
        assert h not in ends; ends.add(h)
    else:
        q,a=pair(right);assert q not in rec[h] and 0<=a<6 and 0<=q<N;rec[h][q]=a
seen=set(); counts=Counter()
def signature(h):
    # For each coordinate: canonical restricted-growth pattern of past guesses.
    # For the next guess record the first matching past row, or len(h) for fresh.
    cats=defaultdict(list)
    for j in range(6):
        col=[int(D[q,j]) for q,_ in h]; tag=tuple(col.index(x) for x in col)
        opts=[col.index(x) if x in col else len(col) for x in range(5)]
        cats[tag].append(np.array(opts)[D[:,j]])
    blocks=[np.sort(np.stack(cols,axis=1),axis=1) for cols in cats.values()]
    # all 15,625 guesses independently classified, including those omitted by the solver
    return np.unique(np.concatenate(blocks,axis=1),axis=0,return_index=True,return_inverse=True)[1:]
def audit(h,S):
    seen.add(h);k=8-len(h);assert len(S)>0 and h in ends
    reps,idx=signature(h); marked={}
    for q,a in rec[h].items():
        cl=int(idx[q]);assert cl not in marked;marked[cl]=(q,a)
    C=(6**(k-1)-1)//5
    for cl,r in enumerate(reps):
        q,a=marked.get(cl,(r,None)); f=np.sum(D[S]==D[q],axis=1)
        if a is None:
            assert (max(np.bincount(f.astype(int),minlength=7)[:6])>C or (f[0]<6 and np.all(f==f[0]))),(h,r,k)
            counts['capacity orbits']+=1
        else:
            counts['recursive orbits']+=1;audit(h+((q,a),),S[f==a])
audit((),np.arange(N));assert seen==ends and set(rec)<=ends
print('PASS: unrestricted 8 guesses impossible;',len(seen),'states;',dict(counts))
