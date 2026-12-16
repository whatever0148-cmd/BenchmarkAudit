"""Exploratory stress test. Fix before running. Seeds 100..129. 16 bootstrap trees, k=2,5,10."""
from extra import *
from sklearn.datasets import load_breast_cancer
def main():
    with open('results/trees.csv','w',newline='') as out:
        wr=csv.writer(out)
        wr.writerow('dataset seed k leader lower union reuse pooled progress optimal'.split())
        for ds,loader in [('cancer',load_breast_cancer),('digits',load_digits)]:
            X,y=loader(return_X_y=True)
            for s in range(100,130):
                tr,te=train_test_split(np.arange(len(y)),test_size=.5,stratify=y,random_state=s)
                rng=np.random.default_rng(s)
                pred=[]
                for j in range(16):
                    ix=rng.choice(tr,len(tr))
                    pred.append(DecisionTreeClassifier(random_state=16*s+j).fit(X[ix],y[ix]).predict(X[te]))
                try: w,r,d,a=margins(y[te],np.array(pred).T)
                except ValueError: continue
                for k in (2,5,10):
                    ids=exact(a,d,k)
                    b=baselines(a,d,k)
                    h=progress(a,d,k)
                    assert b[0]<=len(ids)<=min(*b[1:],h)
                    wr.writerow([ds,s,k,w,*b,h,len(ids)])
                out.flush()
if __name__=='__main__':main()
