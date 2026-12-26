"""Enumerate every informative OR test of the three-triple family."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod
import json
from pathlib import Path


def main():
    base = Path(__file__).resolve().parent
    pools = (7,56,448)
    groups = [list(range(3)),list(range(3,6)),list(range(6,9)),list(range(9,23))]

    def bits(items):
        return sum(1 << i for i in items)

    family = [s for c in combinations(range(23),7)
              if all((s := bits(c)) & h for h in pools)]
    if not (len(family)==67509): raise ValueError('assertion failed')
    refs = {
        'L9+': (9, True, 44933), 'L72-': (513, False, 29843),
        '1537+': (1537, True, 45199), '3584+': (3584, True, 38367)
    }
    families = {name: [s for s in family if bool(s&q)==side]
                for name,(q,side,_) in refs.items()}
    if not (all(len(families[name])==size for name,(_,_,size) in refs.items())): raise ValueError('assertion failed')

    def check(shape):
        inside = sorted(range(3),key=lambda i:-shape[i])
        # Relabel three exchangeable triples so the most heavily tested comes first.
        normalized = [shape[i] for i in inside]+[shape[3]]
        q=bits(i for g,n in zip(groups,normalized) for i in g[:n])
        neg=sum(not (s&q) for s in family)
        if min(neg,len(family)-neg)==0 or max(neg,len(family)-neg)>2**16:
            return
        x,y,_,z = normalized
        if x>=2:
            # One of bits 0,1 defective; bit 2 normal. Remaining 20 form U7.
            if not (q&3==3): raise ValueError('assertion failed')
            if 'pair×U7' not in families:
                families['pair×U7']=[s for s in family if s&7 in (1,2)]
                if not (len(families['pair×U7'])==2*len([s for s in family if s&7==1])): raise ValueError('assertion failed')
            name='pair×U7'
            side=True
        elif y: name,side='L9+',True
        elif (x and z<=1) or (not x and z==1): name,side='L72-',False
        elif x: name,side='1537+',True
        elif z==2:
            # Exchange bit 0 with bit 10: the normal pair (0,9) becomes (10,9).
            # Triple 7 still contains a defective in bits 1 or 2.
            name,side='L72- swapped',False
            if name not in families:
                swap=lambda s: s^1025 if bool(s&1)!=bool(s&1024) else s
                families[name]=[swap(s) for s in families['L72-']]
                if not (len(set(families[name]))==29843): raise ValueError('assertion failed')
                if not (all(all(s&h for h in pools) for s in families[name])): raise ValueError('assertion failed')
        else: name,side='3584+',True
        if not (all(bool(s&q)==side for s in families[name])): raise ValueError((shape,name))
        return dict(shape=shape,canonical_query=q,negative=neg,positive=len(family)-neg,
                    weight=prod(comb(len(g),n) for g,n in zip(groups,shape)),
                    source=name,side=int(side))

    rows=[r for shape in product(range(4),range(4),range(4),range(15)) if (r:=check(shape))]
    if not (len(rows)==138): raise ValueError('assertion failed')
    counts=Counter(r['source'] for r in rows)
    weighted=sum(r['weight'] for r in rows)
    if not (json.loads((base/'U448_COVER.json').read_text()) == json.loads(json.dumps(rows))): raise ValueError('assertion failed')
    print(json.dumps(dict(representatives=len(rows),labelled_questions=weighted,counts=counts),indent=2))

    print('PASS U448+: 138 cases after the capacity check; 578,465 labelled tests')

if __name__ == "__main__":
    main()
