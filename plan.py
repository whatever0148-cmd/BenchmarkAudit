"""Input CSV header id,label,<system names>. All fields are case sensitive strings."""
import argparse,csv,json
import numpy as np
from audit import margins,loss,exact
def plan(path,k,trusted=()):
    with open(path,encoding='utf-8-sig',newline='') as f:
        header,*rows=csv.reader(f)
    if header[:2]!=['id','label'] or len(header)<4 or len(set(header))!=len(header) or not rows:
        raise ValueError('Expected id,label and at least two distinct system names plus data')
    if any(len(row)!=len(header) or any(not x.strip() or x.strip()!=x for x in row) for row in [header,*rows]):
        raise ValueError('Check missing fields or surrounding spaces')
    if len({r[0] for r in rows})!=len(rows): raise ValueError('IDs must be unique')
    if not 0<=k<=len(rows): raise ValueError('Choose k from zero through the row count')
    arr=np.array(rows)
    w,r,d,a=margins(arr[:,1],arr[:,2:])
    if set(trusted)-set(arr[:,0]): raise ValueError("Unknown trusted ID")
    a[np.isin(arr[:,0],list(trusted))]=0
    ids=exact(a,d,k)
    safe=d-loss(np.delete(a,ids,0),k)
    return dict(leader=header[w+2],k=k,minimum=len(ids),review_ids=arr[sorted(ids),0].tolist(),
        condition='Only if every review confirms and at most k unchecked labels are incorrect. Recompute after corrections.',
        rivals=[dict(name=header[j+2],margin=int(m),worst_before_new_checks=int(b),worst_if_confirmed=int(c))
                for j,m,b,c in zip(r,d,d-loss(a,k),safe)])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv')
    p.add_argument('k',type=int)
    p.add_argument('--trusted',nargs='*',default=[],help='IDs already verified in the updated CSV')
    args=p.parse_args()
    print(json.dumps(plan(args.csv,args.k,args.trusted),indent=2))
