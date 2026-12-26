from fractions import Fraction as Q
from itertools import product
import sys
# Discrete, strictly increasing benefit, arbitrary cost; compare all maximizers.
x=tuple(range(4)); ps=tuple(Q(i,8) for i in range(9))
n=ties=0
for steps in product(range(1,4), repeat=3):
    f=(0,steps[0],sum(steps[:2]),sum(steps))
    for g in product(range(-2,3),repeat=4):
        prev=None
        for p in ps:
            w=[p*Q(a,8)+b for a,b in zip(f,g)]
            m=[i for i in x if w[i]==max(w)]
            if '--mut' in sys.argv and p==Q(1,2): m=[3]
            if prev is not None and max(prev)>min(m): raise ValueError((f,g,p,prev,m))
            ties+=len(m)>1; prev=m; n+=1
# Smooth example: F=x, G=-x^2/16 => optimizer p, then changed cost G=-x/4 => all choose zero.
for p in ps:
    for j in range(17):
        z=Q(j,16)
        if p*p/8-p*p/16-(p*z/8-z*z/16)!=(p-z)**2/16: raise ValueError('quadratic')
        if p*z/8-z/4>0: raise ValueError('boundary')
print(n,'exact argmax sets;',ties,'ties; 153 quadratic/boundary comparisons')
