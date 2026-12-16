import itertools as it
import numpy as np
from audit import exact
from extra import progress
def encode(n,edges,k):
    a=np.zeros((n+k+(k-2)*len(edges),len(edges)),int)
    a[:k]=2
    for j,(u,v) in enumerate(edges):
        a[[u+k,v+k],j]=2
        a[n+k+j*(k-2):n+k+(j+1)*(k-2),j]=2
    return a,np.full(len(edges),2*k)
def check():
    count=0
    for n in range(2,5):
        e=list(it.combinations(range(n),2))
        for mask in range(1,2**len(e)):
            edges=[uv for j,uv in enumerate(e) if mask>>j&1]
            cover=min(b.bit_count() for b in range(2**n) if all(b>>u&1 or b>>v&1 for u,v in edges))
            for k in range(2,9):
                a,d=encode(n,edges,k)
                assert len(exact(a,d,k))==cover+k
                count+=1
    print('General reduction',count)
    for r in (2,4,8,16,32,64):
        m=sum(r//i for i in range(1,r+1))
        edges=[]
        j=0
        for i in range(r,0,-1):
            for group in range(r//i):
                edges.extend((j,m+group*i+h) for h in range(i))
                j+=1
        a,d=encode(m+r,edges,2)
        h=progress(a,d,2)
        assert h==m+2
        if r<=16: assert len(exact(a,d,2))==r+2
        print(r,h,r+2)
if __name__=='__main__':check()
