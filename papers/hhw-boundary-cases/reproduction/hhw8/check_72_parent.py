"""Independent original-coordinate U72-negative cover and 448-child bindings."""
from pathlib import Path
from itertools import combinations,product
from math import comb
from collections import Counter
import json

def _need(ok):
    if not ok: raise ValueError("check failed")


P=Path(__file__).resolve().parent
def bits(xs):return sum(1<<i for i in xs)
def family(H,N=0):
    return [s for c in combinations(range(23),7) if not (s:=bits(c))&N and all(s&h for h in H)]
def swap(s,p):return bits(p[i] for i in range(23) if s>>i&1)
def main():
    F=family([7,56],72);_need(len(F)==45508)
    refs={}
    for name,q,side,size in [('385+',385,1,33132),('129-',129,0,17927),('384-',384,0,22932)]:
        refs[name]=[s for s in F if bool(s&q)==bool(side)];_need(len(refs[name])==size)
    perm=list(range(23))
    for a,b in [(0,3),(1,4),(2,5),(6,9)]:perm[a],perm[b]=perm[b],perm[a]
    L72=family([7,56,448],513);_need(len(L72)==29843)
    refs['L72']=[swap(s,perm) for s in L72]
    if not (len(set(refs['L72']))==len(L72)): raise ValueError('assertion failed')
    if not (all(not s&72 and s&7 and s&56 and s&896 for s in refs['L72'])): raise ValueError('assertion failed')
    # Positive bit 4 fixes one defective, leaving the full S7 on 20 active items.
    labels=[i for i in range(23) if i not in (3,4,6)]
    refs['S7']=[bits(labels[i] for i in c)|16 for c in combinations(range(20),6) if any(i<3 for i in c)]
    if not (len(refs['S7'])==26384): raise ValueError('assertion failed')
    outside=[i for i in range(23) if i not in (0,1,3,4,5,6)]
    refs['two_pairs']=[bits(c)|(1<<a)|(1<<b) for a,b in product([0,1],[4,5]) for c in combinations(outside,5)]
    if not (len(set(refs['two_pairs']))==24752): raise ValueError('assertion failed')
    rows=[];all_weight=0;checked=0
    for x,y,z in product(range(4),range(3),range(17)):
        q=bits(list(range(3))[:x]+[4,5][:y]+list(range(7,23))[:z])
        w=comb(3,x)*comb(2,y)*comb(16,z);all_weight+=w
        neg=sum(not s&q for s in F);yes=len(F)-neg
        if min(neg,yes)==0:continue
        if y:name,side,lb='S7',1,17
        elif x>=2:name,side,lb='two_pairs',1,17
        elif x and z>=2:name,side,lb='385+',1,17
        elif x:name,side,lb='129-',0,17
        elif z<=2:name,side,lb='384-',0,17
        else:name,side,lb='L72',1,17
        source=refs[name]
        if not (all(s.bit_count()==7 and not s&72 and s&7 and s&56 and bool(s&q)==bool(side) for s in source)): raise ValueError((x,y,z,name))
        checked+=len(source)
        rows.append(dict(x=x,y=y,z=z,q=q,weight=w,no=neg,yes=yes,side=side,source=name,lower=lb))
    if not (all_weight==1<<21 and sum(r['weight'] for r in rows)==1354178): raise ValueError('assertion failed')
    counts=Counter()
    for r in rows:counts[r['source']]+=r['weight']
    if not (counts=={'S7':897946,'two_pairs':194517,'385+':196146,'129-':51,'384-':136,'L72':65382}): raise ValueError('assertion failed')
    # Show a broken old-style claim: U192-negative is a strict superset, not a bijection.
    p=list(range(23));p[3],p[7]=p[7],p[3]
    image={swap(s,p) for s in F};target=set(family([7,56],192))
    if not (image<target and len(target-image)==13559): raise ValueError('assertion failed')
    counterexample=min(target-image)
    saved=json.loads((P/'SUBPARENT_v01.json').read_text())
    if not (saved['rows']==rows and saved['L72_transport']==perm): raise ValueError('assertion failed')
    if not (saved['checked_images']==checked and saved['weighted_sources']==dict(counts)): raise ValueError('assertion failed')
    print('PASS U72-: 80 classes; 1,354,178 informative tests; strict inclusion in U192-')
if __name__=='__main__':main()
