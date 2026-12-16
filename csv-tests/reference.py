"""Run from BenchmarkAudit with .venv/bin/python -B csv-tests/reference.py."""
import inspect
import json
from pathlib import Path
import subprocess
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import extra
import numpy as np

# Expose the selection order without editing the reference implementation.
namespace = vars(extra).copy()
exec(inspect.getsource(extra.progress).replace('return len(ids)', 'return ids'), namespace)
rng = np.random.default_rng(104)
cases = []
for _ in range(600):
    n, m = int(rng.integers(2, 45)), int(rng.integers(2, 10))
    y = rng.integers(4, size=n)
    pred = rng.integers(4, size=(n, m))
    k = int(rng.integers(n+1))
    try:
        w, rivals, d, a = extra.margins(y, pred)
    except ValueError:
        continue
    trusted = np.flatnonzero(rng.random(n) < 0.15)
    a[trusted] = 0
    selected = namespace['progress'](a, d, k)
    assert len(selected) == extra.progress(a, d, k)
    before = d-extra.loss(a, k)
    a[selected] = 0
    after = d-extra.loss(a, k)
    names = [f'S{i}' for i in range(m)]
    rows = ['id,label,'+','.join(names)]
    rows.extend(','.join(map(str, [i, y[i], *pred[i]])) for i in range(n))
    cases.append(dict(args=['\n'.join(rows), str(k), ','.join(map(str, trusted))],
                      leader=names[w], ids=list(map(str, selected)),
                      rivals=[[names[j], int(g), int(b), int(c)]
                              for j,g,b,c in zip(rivals,d,before,after)]))
subprocess.run(['node','csv-tests/test.cjs'], input=json.dumps(cases), text=True, check=True)
