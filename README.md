# Benchmark Audit

**Muhammad Ahmad · Independent project · Working draft**

A voting panel wins by two points. One wrong answer in the key could turn that win into a tie. In a simulation with 10,000 images, **139 different answers could each do it**. Benchmark Audit finds which labels need a second look.

[Try the browser demo](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/#csv) · [Read the paper](BenchmarkAudit.pdf) · [Explore the lab](LAB.md)

## Try to overturn the result

Select **Load example** and set **k = 2**. Atlas gets all five answers right. Both rivals miss C, D and E. Change the recorded answers for C and D from 0 to 1 in a copy of [the example](example.csv). Atlas loses two points and both rivals gain two. All three now score 3 out of 5.

Reset the example. This time, suppose a reviewer confirms C and D unchanged. Mark them trusted and run the audit again. **Only E remains.** Confirm E and neither rival has enough opportunities left to tie. If a reviewer finds an error, correct it and recompute the ranking.

## Why a correction can mean more work

Run `python plan.py example.csv 2 --trusted C` to confirm C unchanged. Only D and E remain. Then run `python plan.py corrected-demo.csv 1 --trusted C`. The [corrected file](corrected-demo.csv) changes only the label for C. Atlas leads 4 to 2 against each rival. A single further error on any of A, B, D or E could erase a lead, so all four need review.

## When the shortcut fails

Progress picks rows that help several comparisons at once. On one deliberately difficult example it chose **282 rows** where **66** were enough. See the appendix for the construction. Use the exact solver when the cost of extra reviews matters.

For the exact answer on the original example, install the dependencies in requirements.txt and run `python plan.py example.csv 2`.

## Research status

Muhammad Ahmad initiated this independent project, reviewed the draft and made edits. OpenAI Codex developed the analysis, ran the experiments and drafted the paper. Independent verification and peer review are pending. Feedback on the proofs, implementation and related work is welcome via Issues.

## Browser audit and follow up experiment | December 2026

[Run the browser audit](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/#csv) or open public-audit/dist/index.html locally. The local file can run offline. Use deidentified predictions. Columns are id,label, then one column per system. The browser uses the Progress heuristic. For an exact plan use plan.py. If a reviewer corrects a label, edit the CSV and rerun with verified IDs. No part of the interface estimates how many labels are wrong.

[Read the new experiment](replication/REPORT.md). This separately scripted synthetic test was performed by Codex for Muhammad Ahmad. It is not independent human verification. It supplements the original paper and does not change its results.

To check the browser implementation after installing the Python dependencies and Node 20 or newer, run python csv-tests/reference.py from this directory.

## LP review experiment

Run `python compare_lp.py` from the repository root after installing requirements.txt. Save a copy of [the results](lp-results.csv) before rerunning because timings change. The browser still uses Progress. Both experimental heuristics report counts only.

The benchmark follows follow.py for 16 bootstrap trees per split and replication/replicate.py for six synthetic classifiers. Seeds 100 through 129 use budgets 2, 5 and 10 on the trees, with budget 1 also included for synthetic data. Excluding tied leaders leaves 264 of 300 comparisons. The six constructed cases use the number of rivals in place of the seed. The LP code adapts a supplied review proposal and checks residual feasibility even when fractional branch variables accompany integral review counts.

| Cases | Exact matches for Progress | Exact matches for LP Progress | Median time in ms for Progress / LP / exact |
| --- | ---: | ---: | --- |
| Binary trees | 50/69 | 69/69 | 1.589 / 0.993 / 4.534 |
| Digits trees | 86/87 | 37/87 | 9.938 / 1.567 / 0.943 |
| Four class synthetic | 108/108 | 92/108 | 1.220 / 0.732 / 0.627 |

These are single run wall times including zero cost cases, excluding training. Fixed execution order and solver startup can affect them. The rounded LP objective is a numerical lower bound estimate. The shorter feasible count matched the optimum in 263 of 264 comparisons. This rule was selected after inspection. The one exception was Digits seed 119 with budget 10. See pages 9 and 10 for the proof and limitations.
