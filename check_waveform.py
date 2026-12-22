"""Exact independence of truncated deterministic waveform scores for p=1.

Represent the mode-u drift by -u and the diffusion by u, u=1,...,m.
The entry of word w is its coefficient with the phase i^#M stripped
off and after multiplication by |w|! / delta^|w|.
Only the candidate search uses pseudorandom numbers.
"""
from math import comb, gcd
from random import Random
from hashlib import sha256
import json

def cost(w):
    return sum(1 if a>0 else 2 for a in w)

def keys(m,r):
    if r>=0:
        yield ()
    for i in range(1,m+1):
        for a in (i,-i):
            if cost((a,))<=r:
                for w in keys(m,r-cost((a,))):
                    yield (a,)+w

def step(d,words,u,v,t):
    result={}
    for w in words:
        z=d.get(w,0)
        for l in range(1,len(w)+1):
            if w[-l] != -u and not (v and w[-l]==u):
                break
            z+=comb(len(w),l)*t**l*d.get(w[:-l],0)
        if z:result[w]=z
    return result

def reduce_row(row,piv):
    for i in sorted(piv):
        if row[i]:
            c=row[i]
            row=[piv[i][i]*x-c*y for x,y in zip(row,piv[i])]
            g=gcd(*row)
            if g:row=[x//g for x in row]
    if not any(row):return False
    i=next(i for i,x in enumerate(row) if x)
    piv[i]=row
    return True

def construct(m,r,seed):
    rng=Random(seed)
    words=list(keys(m,r))
    basis=[w for w in words if w and w[-1]>0]
    n=len(basis)
    denom=n*r*(r+1)
    piv={}
    fragments=[]
    t_sum=0
    pre={():1}
    for k in range(2000):
        slots=[(rng.randint(1,m),rng.randint(0,1),rng.randint(1,r+1)) for _ in range(r)]
        tmp=pre
        for slot in slots:
            tmp=step(tmp,words,*slot)
        accepted=False
        for parity in (0,1):
            row=[]
            for w in basis:
                z=sum(a>0 for a in w)
                row.append(0 if z%2!=parity else (-1)**(z//2)*tmp.get(w,0))
            if reduce_row(row,piv):
                fragments.append((parity,slots))
                for u,v,t in slots:
                    pre=step(pre,words,u,0,t)
                    t_sum+=t
                accepted=True
                break
        if accepted and len(fragments)==n:
            break
    assert len(fragments)==n==len(piv)
    assert t_sum<=denom
    data=json.dumps({'m':m,'R':r,'denominator':denom,'fragments':fragments},separators=(',',':'))
    print('m',m,'R',r,'rank',n,'slots',n*r,'time',str(t_sum)+'/'+str(denom))
    print('waveform sha256',sha256(data.encode()).hexdigest())

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for m,r in [(1,7),(2,3)]:
        construct(m,r,3405)
