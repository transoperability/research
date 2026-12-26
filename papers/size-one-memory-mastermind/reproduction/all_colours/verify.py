"""Check four-peg local certificates, the finite seed, and the finite inputs for the birth schedule. Python 3."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import argparse

HERE = Path(__file__).resolve().parent
HIGH = 99
Z = -1

def require(ok, context):
    if not ok:
        raise ValueError(context)

def read(name):
    return json.loads((HERE / name).read_text())

def score(q, s):
    return sum(x == y for x, y in zip(q, s))

def word(text):
    return tuple(Z if x == 'Z' else int(x) for x in text)

def fixed(mapping):
    return {path: {'op': 'fixed', 'q': word(q)} for path, q in mapping.items()}

def check_scheme(name, cells, budget, steps, grids=(), external=(), complete=False, reserved=None):
    """One HIGH coordinate expands to t independent choices. Budget is budget+t."""
    reached = set()
    counts = Counter()

    def visit(path, group):
        reached.add(path)
        left = budget - len(path)
        spec = steps[path] if path in steps else {'op': 'grid' if path in grids else 'scan'}
        op = spec['op']
        counts[op] += 1
        if op == 'scan':
            coefficients = Counter(q.count(HIGH) for q in group)
            require(coefficients[0] <= left and coefficients[1] <= 1
                    and max(coefficients, default=0) <= 1, (name, path, coefficients, left))
            return
        if op == 'grid':
            require(reserved not in group, (name, path, 'reserved grid member'))
            axes = list(map(set, zip(*group)))
            require(set(product(*axes)) == group, (name, path, 'Cartesian shape'))
            variable = [axis for axis in axes if len(axis) > 1 or HIGH in axis]
            require(len(variable) == 2, (name, path, 'two variable axes'))
            (a, b), (d, e) = [(len(axis - {HIGH}), int(HIGH in axis)) for axis in variable]
            require(max(a, d) <= left, (name, path, 'unequal sizes', a, d, left))
            if b == e and a == d:
                require(a + 1 <= left, (name, path, 'equal sizes'))
            if b != e:
                t = (d-a) // (b-e)
                require(t < 0 or a+b*t == 0 or a+b*t+1 <= left+t,
                        (name, path, 'crossing sizes', t))
            return
        require(op in {'fixed', 'split'}, (name, path, op))
        q = tuple(spec['q'])
        require(len(q) == 4 and HIGH not in q and q != reserved, (name, path, q))
        require((q in group) == (path not in external), (name, path, 'candidate', q))
        require(left >= 1, (name, path, 'budget before probe'))
        for ans in range(4):
            child = {s for s in group if score(q, s) == ans}
            if child:
                visit(path + str(ans), child)

    visit('', cells)
    require(set(steps) | set(grids) <= reached, (name, 'unreachable instruction'))
    if complete:
        require(set(steps) == reached, (name, 'missing instruction', reached-set(steps)))
    print(name, dict(sorted(counts.items())))

def local():
    alphabet = (*range(5), HIGH)
    all_words = list(product(alphabet, repeat=4))
    first = word('0000')
    families = [(1, 2, '1000', {'':'0010','1':'1021','12':'1120','13':'1022','2':'0001'},
                 ('0','11','121'), ('','2')),
                (2, 2, '0100', {'':'0201','1':'0310','12':'1300','13':'0320','2':'0210','3':'0202'},
                 ('11','121','21'), ()),
                (2, 3, '0100', {'':'0200','2':'1201','21':'1210'}, (), ('','2','21'))]
    for a, b, second, probes, grids, external in families:
        cells = {s for s in all_words if score(first,s)==a and score(word(second),s)==b}
        check_scheme(f'first two scores {a},{b}', cells, 6, fixed(probes), grids, external)

    root = word('1000')
    def shifted(limit, ans):
        alphabet = (Z, *range(limit), HIGH)
        return {s for s in product(alphabet, repeat=4)
                if s[0] >= 1 and s[1:].count(Z)==1 and score(root,s)==ans}
    probes = {'':'2Z00','2':'1Z01','1':'11Z0','11':'120Z','0':'10Z1'}
    check_scheme('diagonal score 2, m=3+t', shifted(3,2), 4, fixed(probes))
    cells = shifted(5,1)
    require(Counter(s.count(HIGH) for s in cells)=={0:120,1:66,2:9}, 'score-1 count')
    check_scheme('diagonal score 1, m=5+t', cells, 6, read('plan.json'),
                 complete=True, reserved=word('1Z11'))

def small():
    for m in (3,4):
        model = read('small.json')[f'm{m}']
        edges = {(tuple(q),a):tuple(nxt) for q,a,nxt in model['edges']}
        require(len(edges)==len(model['edges']), 'duplicate small key')
        secrets = {s for s in product(range(Z,m),repeat=4)
                   if s[0]>=1 and s[1:].count(Z)==1 and score(word('1000'),s)==1}
        def walk(group, q, left):
            require(left>0 and q in group, (m,q,'candidate or budget'))
            for a in range(4):
                child = {s for s in group if score(q,s)==a}
                if child:
                    require(q!=word('1Z11'), (m,'live reserved marker'))
                    walk(child, edges[q,a], left-1)
        walk(secrets, tuple(model['root']), m+1)
        print('finite score-1 base',m,len(secrets),'secrets')
    families = {a:[s for s in product(range(Z,2),repeat=4)
                   if s[0]==1 and s[1:].count(Z)==1 and score(word('1000'),s)==a]
                for a in range(4)}
    require([len(families[a]) for a in range(4)]==[0,3,6,3], 'm=2 sizes')
    require(Counter(score(word('Z0ZZ'),s) for s in families[2])=={0:2,1:2,2:2}, 'm=2 probe')
    print('m=2 score-2 repaired probe', '2/2/2')

def replay(model, c, limit):
    require((model['p'],model['c'],model['k'],model['kind'],model['first'])==(4,c,limit,'b','0000'),
            ('model',c))
    words=list(product(range(c), repeat=4))
    edges={tuple(map(int,key.split('|'))):v for key,v in model['table'].items()}
    hist=Counter()
    live=set()
    for secret in words:
        i=0
        for turn in range(1,limit+1):
            q=words[i]
            a=score(q,secret)
            if a==4:
                hist[turn]+=1
                break
            live.add(q)
            i=edges[i,a]
            require(0<=i<len(words), ('invalid move',c,i))
        else:
            raise ValueError(('over budget',c,secret))
    require(max(hist)==limit, ('maximum',c,hist))
    return hist,live

def seed():
    for c,limit in ((3,5),(4,6)):
        hist,_=replay(read(f'finite{c}.json'),c,limit)
        print('small colour count',c,'secrets',sum(hist.values()),'worst',max(hist))
    hist,live=replay(read('seed5.json'),5,8)
    axes=read('axes.json')
    rows=axes['rows']
    cols=axes['cols']
    require(len(rows)==5 and all(len(r)==3 for r in rows)
            and all(sorted(axis)==list(range(5)) for axis in (*zip(*rows),cols)), 'invalid seed axes')
    blocked=[]
    for n in range(5,10):
        used=[s for s in range(5) if 0<=n-1-s<5 and tuple(rows[n-1-s])+(cols[s],) in live]
        require(len(used)<=1 and n-1 not in used, ('seed cut',n,used))
        blocked.append(used)
    print('seed',sum(hist.values()),'secrets, worst',max(hist),'initial blocked columns',blocked)

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true',
                        help='also replay all 327,015 secrets for 5 through 17 colours')
    args = parser.parse_args()
    local()
    small()
    seed()
    print('PASS symbolic local budgets and finite proof inputs')
    if args.replay:
        total=0
        for c in range(5,18):
            name = 'seed5.json' if c==5 else f'tables/strategy_{c}.json'
            hist,_ = replay(read(name),c,c+3)
            total += sum(hist.values())
            print(c,sum(hist.values()),max(hist),hist[max(hist)])
        print('total',total)
