"""Run from replication with ../.venv/bin/python -B replicate.py."""
import csv
import sys
from itertools import combinations, product
from pathlib import Path

import numpy as np
import scipy
import sklearn
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from audit import exact, margins
from extra import progress


def benchmark(seed):
    X, y = make_classification(n_samples=600, n_features=16, n_informative=8,
                              n_redundant=3, n_classes=4, n_clusters_per_class=2,
                              class_sep=0.8, flip_y=0.08, random_state=seed)
    train, test, labels, truth = train_test_split(
        X, y, test_size=0.4, stratify=y, random_state=seed)
    scaler = StandardScaler().fit(train)
    train, test = scaler.transform(train), scaler.transform(test)
    models = [LogisticRegression(max_iter=2000), SVC(), KNeighborsClassifier(7),
              GaussianNB(), DecisionTreeClassifier(random_state=seed),
              RandomForestClassifier(n_estimators=100, random_state=seed)]
    pred = np.column_stack([m.fit(train, labels).predict(test) for m in models])
    return truth, pred, [type(m).__name__ for m in models]


def enumerate_minimum(y, pred, k, ids):
    scores = (pred == y[:, None]).sum(axis=0)
    winner = scores.argmax()
    assert (scores == scores.max()).sum() == 1
    threats = set()
    for size in range(1, k + 1):
        for rows in combinations(range(len(y)), size):
            choices = [[c for c in range(4) if c != y[i]] for i in rows]
            for values in product(*choices):
                changed = y.copy()
                changed[list(rows)] = values
                counts = (pred == changed[:, None]).sum(axis=0)
                if np.delete(counts, winner).max() >= counts[winner]:
                    threats.add(frozenset(rows))

    def safe(checked):
        return all(not threat.isdisjoint(checked) for threat in threats)

    assert safe(set(ids))
    for size in range(len(y) + 1):
        if any(safe(rows) for rows in combinations(range(len(y)), size)):
            return size
    raise AssertionError("Checking every label must suffice")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(sys.version.split()[0], np.__version__, scipy.__version__, sklearn.__version__)
    rows = []
    for seed in range(100, 130):
        truth, pred, names = benchmark(seed)
        for n, budgets in [(240, (1, 2, 5, 10)), (8, (1, 2))]:
            y, p = truth[:n], pred[:n]
            scores = (p == y[:, None]).sum(axis=0)
            if (scores == scores.max()).sum() > 1:
                for k in budgets:
                    rows.append([seed, n, k, 'tie', 0, '', '', '', ''])
                continue
            w, _, d, a = margins(y, p)
            assert w == scores.argmax()
            for k in budgets:
                ids = exact(a, d, k)
                h = progress(a, d, k)
                assert len(set(ids)) == len(ids) <= h <= n
                check = ''
                if n == 8:
                    check = enumerate_minimum(y, p, k, ids)
                    assert check == len(ids)
                rows.append([seed, n, k, names[w], d.min(), len(ids), h, h-len(ids), check])
    assert len(rows) == 180
    with (HERE / 'results.csv').open('w', newline='') as out:
        writer = csv.writer(out)
        writer.writerow('seed n k leader margin exact progress gap enumerated'.split())
        writer.writerows(rows)


if __name__ == '__main__':
    main()
