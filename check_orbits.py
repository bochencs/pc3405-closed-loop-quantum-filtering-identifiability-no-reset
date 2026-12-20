"""Exact orbit tests over the real Hermitian basis written as integer complex entries."""
from fractions import Fraction as F
from collections import deque

def coeff(d,k):
    return [F(i==k) for i in range(d)]

def encode(d,a,b):
    return [(a,b) if i==j else (0,0) for i,j in [(i,j) for i in range(d) for j in range(d)]]

def conj(z):
    return z[0],-z[1]

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]

def add(*zs):
    return tuple(sum(z[k] for z in zs) for k in [0,1])

def flatten(X):
    return [F(x) for z in X for x in z]

def h(d,i,j):
    return [(0,int(k==i and l==j or k==j and l==i)) for k in range(d) for l in range(d)]

def comm(A,X,d):
    sub=lambda z,w:(z[0]-w[0],z[1]-w[1])
    return [add(*[sub(mul(A[i*d+k],X[k*d+j]),mul(X[i*d+k],A[k*d+j])) for k in range(d)])
            for i in range(d) for j in range(d)]

def homodyne(d,a,X):
    return [mul((a[i]+a[j],0),X[i*d+j]) for i in range(d) for j in range(d)]

def dephase(d,a,X):
    # twice the physical drift, allowed by closure under linear combinations
    return [mul((-(a[i]-a[j])**2,0),X[i*d+j]) for i in range(d) for j in range(d)]

def closure(a,b):
    d=len(a)
    iden=encode(d,1,0)
    queue=deque([(iden,iden)])
    generators=[h(d,i,j) for i in range(d) for j in range(i,d)]
    basis={}
    while queue:
        X,Y=queue.popleft()
        row=flatten(X+Y)
        for k in range(len(row)):
            if row[k]==0:continue
            if k in basis:
                c=row[k]
                row=[x-c*y for x,y in zip(row,basis[k])]
            else:
                basis[k]=[x/row[k] for x in row]
                queue.extend([(comm(g,X,d),comm(g,Y,d)) for g in generators])
                queue.append((homodyne(d,a,X),homodyne(d,b,Y)))
                queue.append((dephase(d,a,X),dephase(d,b,Y)))
                break
    # With full common rotations an equal pair exists iff both maximally mixed
    # states give equal word tests. This is detected by the trace difference.
    diff=any(sum(row[2*i*(d+1)]-row[2*(d*d+i*(d+1))] for i in range(d)) for row in basis.values())
    return len(basis),diff

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for a,b,r,det in [
        ((1,-1),(-1,1),4,False),
        ((1,-1),(2,-2),8,True),
        ((1,-1,0),(-1,1,0),18,True),
        ((0,1,1),(0,1,2),18,True),
        ((0,1,1),(1,0,1),18,True),
        ((0,1,1),(0,1,1),9,False)]:
        val=closure(a,b)
        print(a,b,val)
        assert val==(r,det)
