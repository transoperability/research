"""Consume the saved outer table and reject real mutated table inputs."""
import copy,itertools,json,math
from pathlib import Path
from functools import lru_cache
P=Path(__file__).resolve().parent
def mask(xs):return sum(1<<i for i in xs)
@lru_cache(None)
def family(H,N=0):
    return tuple(s for c in itertools.combinations(range(23),7)
                 if not (s:=mask(c))&N and all(s&h for h in H))
def avoid(H,q):
    value=0
    for sub in range(1<<len(H)):
        blocked=q
        for j,h in enumerate(H):
            if sub>>j&1:blocked|=h
        value+=(-1)**sub.bit_count()*math.comb(23-blocked.bit_count(),7)
    return value
def need(ok):
    if not ok:raise ValueError('assertion failed')
def check(doc):
    for board,H in [('U',(7,56)),('V',(7,25))]:
        F=family(H);common=H[0]&H[1]
        groups=[[i for i in range(23) if ((bool(H[0]>>i&1),bool(H[1]>>i&1))==sig)]
                for sig in [(True,False),(False,True),(False,False),(True,True)]]
        expected={}
        for a,b,o,c in itertools.product(*(range(len(g)+1) for g in groups)):
            if a>b:continue
            q=mask(groups[0][:a]+groups[1][:b]+groups[2][:o]+groups[3][:c])
            no=avoid(H,q)
            if no==0 or no==len(F):continue
            weight=math.prod(math.comb(len(g),z) for g,z in zip(groups,(a,b,o,c)))*(2 if a!=b else 1)
            expected[q]=(no,len(F)-no,weight)
        rows=doc[board]['rows'];need(len(rows)==len(expected))
        if not (len({r['q'] for r in rows})==len(rows)): raise ValueError('assertion failed')
        for r in rows:
            q=r['q'];need(q in expected)
            if not ((r['no'],r['yes'],r['weight'])==expected[q]): raise ValueError('assertion failed')
            if not (r['lower']==18): raise ValueError('assertion failed')
            name,side=r['source'],r['side']
            if name=='fixed defective, M(6,20)':need(common&q and side==1)
            elif name=='negative, fixed defective, M(6,20)':need(common and not q&common and q.bit_count()<=2 and side==0)
            elif name=='independent pair + S7':need(side==1 and any((q&h&~common).bit_count()>=2 for h in H))
            elif name=='negative, independent pair + S7':need(board=='U' and side==0 and q.bit_count()==1)
            else:
                refs={'U200+':(200,1),'U9+':(9,1),'U72-':(72,0),'U192-':(192,0),'U448+':(448,1),
                      'V224+':(224,1),'V104+':(104,1),'V42+':(42,1)}
                if not (name in refs and name.startswith(board)): raise ValueError('assertion failed')
                core,polarity=refs[name];need(side==polarity)
                sub=tuple(s for s in F if bool(s&core)==bool(polarity))
                if not (sub and all(bool(s&q)==bool(side) for s in sub)): raise ValueError((board,q,name))
    return True
def main():
    doc=json.loads((P/'ASSEMBLY_v02.json').read_text());check(doc)
    controls=[]
    for name in ['deleted_representative','flipped_polarity','changed_multiplicity','wrong_core','false_lower']:
        bad=copy.deepcopy(doc)
        if name=='deleted_representative':bad['U']['rows'].pop()
        elif name=='flipped_polarity':next(r for r in bad['V']['rows'] if r['source']=='V42+')['side']^=1
        elif name=='changed_multiplicity':bad['U']['rows'][0]['weight']+=1
        elif name=='wrong_core':next(r for r in bad['U']['rows'] if r['source']=='U72-')['source']='U9+'
        else:bad['V']['rows'][0]['lower']=19
        try:check(bad)
        except ValueError:controls.append(dict(name=name,rejected=True))
        else:raise RuntimeError('mutated table accepted: '+name)
    out=dict(status='PASS',classes=223,mutations=controls,
             scope='actual saved-table validation; accepted named lower-family costs are premises')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
