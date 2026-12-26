"""Replay deterministic newest-pair policies and test the timed retention boundary."""
import json
from itertools import product
from math import prod
from pathlib import Path
from check import Oracle, feedback, play_one

def next_state(question, answer, turn):
    """The newest pair plus the turn on which its answer arrived."""
    return question, answer, turn

def verify_selective_boundary(board, index, allowed):
    opening, second = index('220'), index('302')
    shared_answer = 5  # (1, 1) in the black * 4 + white encoding.
    initial_replies = (2, 8)  # (0, 2), (2, 0).
    old_pairs = [(opening, reply) for reply in initial_replies]
    newest = (second, shared_answer)
    posteriors = []
    for old in old_pairs:
        after_first = dict(board.children(board.all, opening))[old[1]]
        assert allowed(after_first) == (second,)
        posteriors.append(dict(board.children(after_first, second))[shared_answer])
    forced = [allowed(state) for state in posteriors]
    assert forced == [(index('012'),), (index('200'),)]
    assert not set(forced[0]).intersection(forced[1])
    assert next_state(*newest, 2) == next_state(second, shared_answer, 2)
    timed_selective_states = [(old_pairs[0], 3), (newest, 3)]
    assert len(set(timed_selective_states)) == 2
    policy_at_turn_three = dict(zip(timed_selective_states, (q for (q,) in forced)))
    assert tuple(policy_at_turn_three[key] for key in timed_selective_states) == (
        index('012'), index('200')
    )
    print('Selective retention with a clock separates the two turn-three histories (local only).')

def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    data=json.loads((Path(__file__).resolve().parent/'data'/'clock-3x4.json').read_text())
    words=list(product(range(4),repeat=3))
    rows=((1,1,2,2),(2,1,1,2),(1,2,2,1))
    weights=[prod(row[x] for row,x in zip(rows,w)) for w in words]
    assert data['weights']==weights and sum(weights)==216
    board=Oracle(3,4)
    best,allowed=board.recurrence(weights)
    assert best(board.all)==646
    visits=0
    def compatible(todo,policy):
        nonlocal visits
        visits+=1
        if not todo:return True
        options=None
        for idx,(S,key) in enumerate(todo):
            opts=allowed(S)
            if key in policy:
                opts=tuple(q for q in opts if q==policy[key])
            if not opts:return False
            if options is None or len(opts)<len(options):chosen,options=idx,opts
        S,key=todo[chosen]
        for q in options:
            children=[(T,next_state(q,a,key[2]+1)) for a,T in board.children(S,q)]
            if compatible(todo[:chosen]+todo[chosen+1:]+children,{**policy,key:q}):
                return True
        return False
    assert not compatible([(board.all,(-1,-1,0))],{})
    depth=[]
    for i,secret in enumerate(words):
        q=data['first']
        for k in range(1,65):
            if words[q]==secret:break
            ans=feedback(words[q],secret)
            q=data['table']['|'.join(map(str, next_state(q, ans, k)))]
        else:raise ValueError(secret)
        depth.append(k)
    cost=sum(a*b for a,b in zip(weights,depth))
    assert cost==647
    # Exhibit forced collisions at the same time for each possible optimum opening.
    def index(code):
        return words.index(tuple(map(int,code)))
    assert {words[q] for q in allowed(board.all)}=={(2,2,0),(3,1,3)}
    paths=[('220',(0,2),'302','012'),('220',(2,0),'302','200'),
           ('313',(2,0),'231','311'),('313',(0,2),'231','130')]
    for opening,reply,second,third in paths:
        state=dict(board.children(board.all,index(opening)))[reply[0]*4+reply[1]]
        assert allowed(state)==(index(second),)
        state=dict(board.children(state,index(second)))[5]
        assert allowed(state)==(index(third),)
    verify_selective_boundary(board, index, allowed)
    # The 647 policy works with the clock erased.
    plain={}
    for key,q in data['table'].items():
        prefix=key.rsplit('|',1)[0]
        assert plain.setdefault(prefix,q)==q
    plain_depths=play_one(words,data['first'],plain)
    assert sum(w*k for w,k in zip(weights,plain_depths))==647
    # Synthesize a latched bit from the published full-memory recurrence.
    # Store whether the opening reply was (0,2), and never update it again.
    opening=index('220')
    latch={}
    for i,secret in enumerate(words):
        state=board.all
        q=opening
        bit=0
        while q!=i:
            ans=feedback(words[q],secret)
            if q==opening:bit=int(ans==2)
            state=dict(board.children(state,q))[ans]
            next_q=allowed(state)[0]
            assert latch.setdefault((q,ans,bit),next_q)==next_q
            q=next_q
    saved_sum=0
    for i,secret in enumerate(words):
        bit=0
        q=opening
        for turn in range(1,65):
            if q==i:break
            ans=feedback(words[q],secret)
            if q==opening:bit=int(ans==2)
            q=latch[q,ans,bit]
        else:raise RuntimeError('nonterminating latched policy')
        saved_sum+=weights[i]*turn
    assert saved_sum==646
    print('Two forced collisions on turn 2; last-pair 647; latched first-reply bit 646.')
    print('3x4 independent deck, total weight 216, full 646, perfect-clock last-pair 647')
    print('No optimal timed policy:', visits, 'branch nodes; witness replay:',len(depth),'secrets')
    print('PASS')
if __name__=='__main__':main()
