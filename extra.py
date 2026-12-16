from run import *
def q(u,v,d,k):
    excess=np.maximum(0,2*u+v-d+1)
    b=np.maximum((excess+1)//2,excess-u)
    cap=np.where(d>k,np.maximum(0,u+k-d+1),b)
    return np.where(d>2*k,0,np.minimum(cap,b))
def progress(a,d,k):
    ids=[]
    x=a.copy()
    u,v=(x==2).sum(0),(x==1).sum(0)
    while (need:=q(u,v,d,k)).any():
        gain2=(need-q(np.maximum(0,u-1),v,d,k))
        gain1=(need-q(u,np.maximum(0,v-1),d,k))
        score=(x==2)@gain2+(x==1)@gain1
        assert score.max()>0
        i=((2*len(d)+1)*score+x@(need>0)).argmax()
        ids.append(i)
        u-=x[i]==2
        v-=x[i]==1
        x[i]=0
    assert (loss(x,k)<d).all()
    return len(ids)
def main():
    y0,vs=votes()
    c=np.array([np.bincount(v,minlength=10) for v in vs])
    ref=np.load('data/counts.npy')
    print('raw, aggregate, cells different, min difference',c.sum(),ref.sum(),(c!=ref).sum(),(c-ref).min())
    out=open('results/extra.csv','w',newline='')
    wr=csv.writer(out)
    wr.writerow('dataset seed k optimal progress proxy_disagreements checked_disagreements'.split())
    for ds in ['digits','wine','panels','aggregate']:
        for s in range(20):
            if ds=='aggregate':
                y,p=panels(y0,[np.repeat(np.arange(10),r.astype(int)) for r in ref],s)
            else:
                f=np.load(f'results/{ds}{s}.npz')
                y,p=f['y'],f['p']
            if ds=='panels':
                rng=np.random.default_rng(s)
                hold=np.array([np.bincount(rng.permutation(v)[24:],minlength=10) for v in vs])
                disagree=hold[np.arange(len(y)),y]<hold.max(1)
            try: w,r,d,a=margins(y,p)
            except ValueError: continue
            for k in [1,2,5,10]:
                ids=exact(a,d,k)
                h=progress(a,d,k)
                assert len(ids)<=h
                wr.writerow([ds,s,k,len(ids),h]+([disagree.sum(),disagree[ids].sum()] if ds=='panels' else ['','']))
    out.close()
if __name__=='__main__': main()
