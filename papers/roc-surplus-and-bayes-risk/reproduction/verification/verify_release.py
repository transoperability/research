from fractions import Fraction as F


def check(condition):
    if not condition:
        raise ValueError('exact replay failed')


for i in range(21):
    c = F(1,3) + F(8,3)*i/20
    a, b = F(1,3), F(3)
    null = [(F(1,2), F(4,5)), (F(3), F(1,5))]
    surplus = sum(p*(x-c) for x,p in null if x>c)
    transform = (b-a)*sum(p*max(0,(x-a)/(b-a)-(c-a)/(b-a)) for x,p in null)
    bayes = sum(p*min(c,x) for x,p in null)/(1+c)
    check(surplus == transform and bayes == (1-surplus)/(1+c))
print('RELEASE_REPLAY_PASS')
