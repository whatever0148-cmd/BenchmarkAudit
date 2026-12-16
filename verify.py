"""Independent enumeration checks for damage, optimality and the graph construction."""
import itertools as it
import numpy as np
from audit import margins,loss,exact,baselines

def verify():
    rng=np.random.default_rng(193)
    cases=0
    for trial in range(550):
        n=rng.integers(2,8)
        y=rng.integers(3,size=n)
        p=rng.integers(3,size=(n,4))
        scores=(p==y[:,None]).sum(0)
        if (scores==scores.max()).sum()!=1: continue
        w,r,d,a=margins(y,p)
        k=trial%4
        # All completions in the Hamming ball, no dependence on damage formula.
        variants=np.array(list(it.product(range(3),repeat=n)))
        variants=variants[(variants!=y).sum(1)<=k]
        s=(variants[:,:,None]==p).sum(1)
        delta=s[:,[w]]-s[:,r]
        flips=variants!=y
        selected=exact(a,d,k)
        optimal=n+1
        for m in range(2**n):
            mask=(m & (1<<np.arange(n)))!=0
            valid=~flips[:,mask].any(1)
            worst=delta[valid].min(0)
            assert np.array_equal(d-worst,loss(a[~mask],k))
            if worst.min()>0: optimal=min(optimal,mask.sum())
        assert optimal==len(selected)
        assert delta[~flips[:,selected].any(1)].min()>0
        cases+=1
    print('Independent exhaustive checks on random unique-leader cases:',cases)
    for n in range(2,5):
        E=list(it.combinations(range(n),2))
        for mask in range(1,2**len(E)):
            edges=[e for j,e in enumerate(E) if mask>>j&1]
            cover=min(m.bit_count() for m in range(2**n) if all(m>>u&1 or m>>v&1 for u,v in edges))
            a=np.zeros((n+2,len(edges)),int)
            for j,(u,v) in enumerate(edges): a[[u,v,n,n+1],j]=2
            assert len(exact(a,np.full(len(edges),4),2))==cover+2
    print('Graph reduction: all 71 nonempty labelled graphs on 2 through 4 vertices passed')
    for m in (0,10,100,1000):
        p=np.zeros((m+6,4),int)
        for i in range(3): p[2*i:2*i+2,i+1]=1
        p[6:,0]=1
        p[6:,1:]=2
        _,_,d,a=margins(np.zeros(m+6,int),p)
        assert len(exact(a,d,1))==6 and baselines(a,d,1)[-1]==m+6
    print('Unbounded greedy construction passed')
if __name__=='__main__': verify()
