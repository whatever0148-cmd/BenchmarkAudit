"""Conditional, exact finite-benchmark audit plans. Rows = examples, columns = systems."""
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

def margins(y, pred):
    y, pred = np.asarray(y), np.asarray(pred)
    if pred.ndim!=2 or pred.shape[1]<2 or y.shape!=(len(pred),):
        raise ValueError("Need n labels and n by m predictions for m >= 2")
    hits = (pred==y[:,None]).astype(int)
    order = np.argsort(-hits.sum(0),kind='stable')
    w, rivals = order[0], order[1:]
    delta = hits[:,[w]] - hits[:,rivals]
    d = delta.sum(0)
    if d.min()==0:
        raise ValueError('tied leaders')
    return w, rivals, d, (pred[:,[w]]!=pred[:,rivals])*(1+delta)

def loss(a,k):
    return np.minimum.reduce([np.full(a.shape[1],2*k),k+(a==2).sum(0),a.sum(0)])

def exact(a,d,k):
    """Select positions to verify. Compress identical damage vectors."""
    if k<0 or int(k)!=k: raise ValueError('invalid residual budget')
    active=loss(a,k)>=d
    if not active.any(): return np.array([],dtype=int)
    a,d=a[:,active],d[active]
    patterns, inv, counts=np.unique(a,axis=0,return_inverse=True,return_counts=True)
    inv=inv.ravel()
    g,r=patterns.shape
    # b_j=1 activates the ones-plus-twos weighted constraint; b_j=0 caps twos.
    twos=(patterns==2).T.astype(int)
    total=patterns.T@counts
    n2=twos@counts
    M2=np.maximum(0,n2+k-d+1)
    M0=np.maximum(0,total-d+1)
    matrix=np.block([[twos,np.diag(M2)],[patterns.T,-np.diag(M0)]])
    lower=np.r_[n2+k-d+1,total-d+1-M0]
    res=milp(np.r_[np.ones(g),np.zeros(r)],integrality=np.ones(g+r),
        bounds=Bounds(0,np.r_[counts,np.ones(r)]),constraints=LinearConstraint(matrix,lower,np.inf),
        options={'mip_rel_gap':0.0,'time_limit':30.0})
    if not res.success or res.mip_gap>1e-8: raise RuntimeError(res.message)
    x=np.rint(res.x[:g]).astype(int)
    ids=np.concatenate([np.flatnonzero(inv==i)[:n] for i,n in enumerate(x) if n])
    assert len(ids)==round(res.fun) and np.all(loss(np.delete(a,ids,0),k)<d)
    return ids

def baselines(a,d,k):
    # Each rival separately: remove highest damages until the residual is safe.
    def need(j,used):
        vals=a[:,j].copy()
        vals[used]=0
        u,v=(vals==2).sum(),(vals==1).sum()
        n=0
        while min(2*k,k+u,2*u+v)>=d[j]:
            if u: u-=1
            else: v-=1
            n+=1
        return np.argsort(-vals,kind='stable')[:n]
    solo=[need(j,[]) for j in range(len(d))]
    union=np.unique(np.concatenate(solo))
    reuse=[]
    for j in np.argsort(d,kind='stable'):
        reuse.extend(need(j,reuse))
    # Dynamic shared exposure: sum damage only over still vulnerable rivals.
    live=a.copy()
    shared=[]
    while (bad:=loss(live,k)>=d).any():
        i=live[:,bad].sum(1).argmax()
        shared.append(i)
        live[i]=0
    for ids in [union,reuse,shared]:
        assert np.all(loss(np.delete(a,np.asarray(ids,int),0),k)<d)
    return max(map(len,solo)),len(union),len(reuse),len(shared)
