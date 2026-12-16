from plan import plan
from extra import q,progress
from audit import loss,exact
import numpy as np
assert plan('example.csv',2)['review_ids']==['C','D','E']
assert plan('example.csv',2,['C'])['minimum']==2
assert plan('example.csv',2,['C','D','E'])['minimum']==0
assert plan('example.csv',1)['minimum']==0
count=0
for u in range(12):
    for v in range(12):
        x=[2]*u+[1]*v
        for k in range(12):
            for d in range(1,13):
                need=next(t for t in range(len(x)+1) if sum(x[t:t+k])<d)
                assert q(u,v,d,k)==need
                count+=1
print('Single rival checks',count)
# Three two-edge arms with common center. Anchors occupy the first two rows.
a=np.zeros((9,6),int)
for j in range(3):
    a[[0,1,2,3+j],2*j]=2
    a[[0,1,3+j,6+j],2*j+1]=2
d=np.full(6,4)
assert progress(a,d,2)==6 and len(exact(a,d,2))==5
print('Progress counterexample passed')
