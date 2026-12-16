"""Run from the project root with Python 3.12 and requirements.txt installed."""
import csv
from time import perf_counter
import numpy as np
from sklearn.datasets import load_breast_cancer, load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from audit import margins, exact
from extra import progress, q
from lp_progress import lp_progress
from replication.replicate import benchmark


def family(r):
    y = np.zeros(r+4, dtype=int)
    p = np.zeros((r+4, r+1), dtype=int)
    p[:2, 1:] = 1
    p[2:4, 0] = 1
    p[2:4, 1:] = 2
    p[4:, 1:] = np.eye(r, dtype=int)
    return y, p


def cases():
    for r in [2, 4, 8, 16, 32, 64]:
        yield "family", r, *family(r), [2]
    for s in range(100,130):
        yield "synthetic", s, *benchmark(s)[:2], [1,2,5,10]
    for name, loader in [('cancer',load_breast_cancer), ('digits',load_digits)]:
        X,y = loader(return_X_y=True)
        for s in range(100,130):
            tr,te = train_test_split(np.arange(len(y)),test_size=.5,stratify=y,random_state=s)
            rng = np.random.default_rng(s)
            pred = []
            for j in range(16):
                ix = rng.choice(tr,len(tr))
                pred.append(DecisionTreeClassifier(random_state=16*s+j).fit(X[ix],y[ix]).predict(X[te]))
            yield name, s, y[te], np.array(pred).T, [2,5,10]


def timed(f,*args):
    t = perf_counter()
    result = f(*args)
    return result, round(1000*(perf_counter()-t),4)


def main():
    with open('lp-results.csv','w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('dataset seed_or_r k max_q lp_lb exact progress lp exact_ms progress_ms lp_ms'.split())
        for name,s,y,p,budgets in cases():
            scores = (p==y[:,None]).sum(0)
            if (scores==scores.max()).sum()>1:
                continue
            _,_,d,a = margins(y,p)
            for k in budgets:
                ids,te = timed(exact,a,d,k)
                h,th = timed(progress,a,d,k)
                (l,b),tl = timed(lp_progress,a,d,k,True)
                m = int(q((a==2).sum(0),(a==1).sum(0),d,k).max())
                assert m <= b <= len(ids) <= min(l,h)
                if name=='family':
                    assert len(ids)==4 and h==s+2
                w.writerow([name,s,k,m,b,len(ids),h,l,te,th,tl])


if __name__=='__main__':
    main()
