import numpy as np,csv
from audit import margins,baselines
from extra import progress
rng=np.random.default_rng(817)
runs=[]
for s in range(20):
    f=np.load(f'results/digits{s}.npz')
    try:w,r,d,a=margins(f['y'],f['p'])
    except ValueError:continue
    runs.append((a,d))
with open('results/order.csv','w',newline='') as out:
    wr=csv.writer(out)
    wr.writerow(['shuffle','union','reuse','pool','progress'])
    for i in range(100):
        vals=[]
        for a,d in runs:
            b=rng.permutation(a)
            vals.append([*baselines(b,d,10)[1:],progress(b,d,10)])
        wr.writerow([i,*np.sum(vals,axis=0)])
