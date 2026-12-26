from itertools import combinations, product
from collections import Counter
from math import prod
def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))
# Enumerate all row types and pairings compatible with Step 2.
# Relabelling colours within a peg does not change a score.
def pairings(rows):
    if not rows:
        yield ()
        return
    for j in range(1,len(rows)):
        for rest in pairings(rows[1:j]+rows[j+1:]):
            yield ((rows[0],rows[j]),)+rest

def score(board,secret):
    return tuple(sum(x==y for x,y in zip(row,secret)) for row in board)
def witness(types, pairs):
    # A colour is represented by the set of rows in which it appears.
    board=[[() for _ in range(3)] for _ in types]
    for u,i in enumerate(types):
        board[u][i]=(u,)
    for i,col in enumerate(pairs):
        for edge in col:
            for u in edge:
                board[u][i]=edge
    left,right=[()]*3,[()]*3
    for i,col in enumerate(pairs):
        for u,v in col:
            if types[u]!=types[v]:
                left[i]=(u,v)
                right[types[u]]=(u,)
                right[types[v]]=(v,)
                return board,left,right,'mixed'
    i=types[0]
    j,k=[t for t in range(3) if t!=i]
    left[j]=board[0][j]
    right[k]=board[0][k]
    v,w=left[j][1],right[k][1]
    if v!=w:
        left[i]=(w,)
        right[i]=(v,)
    return board,left,right,'parallel' if v==w else 'same'
for m in range(1,7):
    counts=Counter()
    for types in product(range(3),repeat=m):
        cols=[pairings(tuple(u for u,t in enumerate(types) if t!=i)) for i in range(3)]
        for pairs in product(*cols):
            board,x,y,kind=witness(types,pairs)
            check(x!=y,True)
            for secret in (x,y):
                check(all(not s or s in [row[i] for row in board] for i,s in enumerate(secret)),True)
            check(score(board,x),score(board,y))
            counts[kind]+=1
    print('rows',m,'configurations',sum(counts.values()),dict(counts))
example=[(1,1,1),(2,2,1),(1,3,2),(2,3,3)]
for s in [(1,4,4),(3,1,2)]:
    check(score(example,s),(1,0,1,0))
print('3 x 4 x 4 example verified')
