# Audit size on overlapping synthetic classes

Progress matched the exact minimum in all 70 full comparisons that required at least one label check. The mean and maximum extra cost were both 0 labels. This shows agreement on these cases only.

We trained six classifiers on each of 30 synthetic four-class datasets. Each test had 240 rows. We asked how many labels must be confirmed unchanged so the accuracy leader stays strictly ahead even if up to k unchecked labels change. The [protocol](PROTOCOL.md) specifies the seeds, models and checks.

Three seeds had tied leaders, excluding 12 of 120 comparisons. Both methods returned zero for 38 of the remaining 108. The table separates those from the primary comparison.

| k | No checks needed | Positive minimum | Progress matched among positive cases |
|---|---:|---:|---:|
| 1 | 19 | 8 | 8 |
| 2 | 16 | 11 | 11 |
| 5 | 3 | 24 | 24 |
| 10 | 0 | 27 | 27 |

## Verification and limits

On eight-row subsets, 16 seeds tied. For the other 14 seeds at two budgets, direct rescoring of all allowed label changes and enumeration of audit subsets confirmed all 28 exact minima and the safety of each returned exact plan. One minimum was zero. Progress matched all 28 counts. Its interface returns only a count, so we did not separately verify its selected rows.

The full cases rely on the existing optimization solver. Both methods share the same margin calculation. Budgets reuse predictions, and small tests reuse full test rows. Results may depend on row order and the chosen synthetic distribution. No human reviewed labels. The experiment does not establish general optimality or estimate real label error rates.

## Reproduce

From the BenchmarkAudit folder run

```sh
cd replication
../.venv/bin/python -B replicate.py
shasum -a 256 results.csv
```

Two runs produced byte-identical [results.csv](results.csv) with SHA-256
`c9fe7d7386d3549582d86f7fb048b68b37a33a6d2d2b4eae970f0306fb1cb152`.
The environment used Python 3.12.15, NumPy 2.5.5, SciPy 1.18.1 and scikit-learn 1.10.0. Keep the parent audit.py, extra.py and run.py available.

Each row represents one seed, test size and budget. Margin counts correct predictions separating first and second place. Gap is Progress minus exact in labels. Ties leave audit fields blank. Only eligible eight-row cases have an enumerated minimum.
