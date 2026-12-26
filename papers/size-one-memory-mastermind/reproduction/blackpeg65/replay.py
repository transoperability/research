"""Replay independently; strict replay state is exactly (last query,last score)."""
import sys,json
from pathlib import Path
from collections import Counter
from itertools import product
tree=[tuple(map(int,l.split())) for l in Path(sys.argv[1]).read_text().splitlines()]
D=list(product(range(5),repeat=6)); trans={};hist=Counter();clash=0
for x in D:
    i=0
    for t in range(1,10):
        row=tree[i]; q=row[0]; assert 0<=q<len(D)
        a=sum(u==v for u,v in zip(x,D[q]))
        if a==6: hist[t]+=1;break
        i=row[1+a];assert 0<=i<len(tree)
        key=(q,a);new=tree[i][0]
        if key in trans and trans[key]!=new:clash+=1
        trans[key]=new
    else:raise ValueError(x)
print('full history',dict(sorted(hist.items())),'total',sum(k*v for k,v in hist.items()),'conflicting transitions seen',clash)
if len(sys.argv)>2:
    assert clash==0
    tab={f'{q}:{a}':v for (q,a),v in trans.items()}
    path=Path(sys.argv[2]);payload={'first':tree[0][0],'next':tab}
    if not path.exists():path.write_text(json.dumps(payload,sort_keys=True,separators=(',',':')))
    assert json.loads(path.read_text())==payload
    data=json.loads(path.read_text());hist2=Counter()
    for x in D:
        q=data['first']
        for t in range(1,10):
            a=sum(u==v for u,v in zip(x,D[q]))
            if a==6:hist2[t]+=1;break
            q=data['next'][f'{q}:{a}']
        else:raise ValueError(x)
    assert hist==hist2; print('PASS strict last-pair strategy',sum(hist.values()),'secrets.')
