import csv
def read(n):
    with open('results/'+n+'.csv') as f: return list(csv.DictReader(f))
def report():
    e=read('extra')
    rows=[]
    for ds in ['digits','wine','panels','cancer','digits16']:
        fresh=ds in ['cancer','digits16']
        for k in (1,2,5,10):
            if fresh and k==1: continue
            t=[r for r in read('trees' if fresh else 'audits') if r['dataset']==ds.replace('16','') and r['k']==str(k) and r['leader']!='tie']
            if not fresh:
                for r in t:
                    z=next(z for z in e if all(z[c]==r[c] for c in ('dataset','seed','k')))
                    assert r['optimal']==z['optimal']
                    r.update(z,pooled=r['greedy'])
            vals=[sum(int(r[c]) for r in t) for c in ['lower','union','reuse','pooled','progress','optimal']]
            rows.append([ds,k,len(t),sum(int(r['optimal'])>0 for r in t),*vals,sum(r['progress']==r['optimal'] for r in t)])
    return rows
if __name__=='__main__':
    for row in report():print(*row)
