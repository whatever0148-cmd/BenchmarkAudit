import csv,zipfile,io
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits,load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier,ExtraTreesClassifier
from sklearn.tree import DecisionTreeClassifier
from audit import margins,exact,baselines,loss

def classifiers(ds,seed):
    X,y={'digits':load_digits,'wine':load_wine}[ds](return_X_y=True)
    tr,te=train_test_split(np.arange(len(y)),test_size=.5,stratify=y,random_state=seed)
    X=StandardScaler().fit(X[tr]).transform(X)
    models=[SVC(),SVC(kernel='linear'),LogisticRegression(max_iter=2000),
        KNeighborsClassifier(3),KNeighborsClassifier(7),
        RandomForestClassifier(n_estimators=80,random_state=seed),
        ExtraTreesClassifier(n_estimators=80,random_state=seed),
        DecisionTreeClassifier(random_state=seed)]
    return y[te],np.column_stack([m.fit(X[tr],y[tr]).predict(X[te]) for m in models])

def votes():
    with zipfile.ZipFile('data/raw.zip') as z:
        f=next(n for n in z.namelist() if n.endswith('.csv') and not n.startswith('__'))
        y=np.full(10000,-1)
        vs=[[] for _ in y]
        for row in csv.DictReader(io.TextIOWrapper(z.open(f))):
            if int(row['is_attn_check']): continue
            i=int(row['cifar10_test_test_idx'])
            if not 0<=i<len(y): continue
            y[i]=int(row['true_label'])
            vs[i].append(int(row['chosen_label']))
    assert min(map(len,vs))>=24 and min(y)>=0
    return y,vs

def panels(y,vs,seed):
    rng=np.random.default_rng(seed)
    # Eight disjoint panels of three responses per image. All-different ties favor first draw.
    p=np.array([rng.permutation(v)[:24] for v in vs]).reshape(len(y),8,3)
    return y,np.where(p[:,:,1]==p[:,:,2],p[:,:,1],p[:,:,0])

def main():
    Path('results').mkdir(exist_ok=True)
    with open('results/audits.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow('dataset seed n k leader margin vulnerable lower union reuse greedy optimal'.split())
        for ds in ['digits','wine','panels']:
            if ds=='panels': raw=votes()
            for s in range(20):
                y,p=panels(*raw,s) if ds=='panels' else classifiers(ds,s)
                np.savez_compressed(f'results/{ds}{s}.npz',y=y,p=p)
                try: win,rivals,d,a=margins(y,p)
                except ValueError as e:
                    if str(e)!='tied leaders': raise
                    for k in [1,2,5,10]: w.writerow([ds,s,len(y),k,'tie',0]+['']*6)
                    continue
                for k in [1,2,5,10]:
                    opt=exact(a,d,k)
                    b=baselines(a,d,k)
                    assert b[0]<=len(opt)<=min(b[1:])
                    w.writerow([ds,s,len(y),k,win,d.min(),sum(loss(a,k)>=d),*b,len(opt)])
                out.flush()
            print('completed',ds,flush=True)
if __name__=='__main__': main()
