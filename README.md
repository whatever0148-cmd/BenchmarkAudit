# Benchmark Audit

**Muhammad Ahmad · Independent project · Working draft**

Which reference labels must be checked to protect an accuracy winner? In one simulated contest a single label change could erase the lead, but ruling out every tie required 139 confirmations.

[Interactive example](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/) · [Paper](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/BenchmarkAudit.pdf) · [Python code and results](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/BenchmarkAudit.zip)

## Reproduce the example

Install the dependencies in requirements.txt, then run `python plan.py example.csv 2`. Confirming C, D and E protects Atlas against both rivals if at most two unchecked labels are wrong. Any correction requires a fresh calculation. See the lab guide for the full experiment.

## Research status

Muhammad Ahmad initiated this independent project. OpenAI Codex developed the analysis, ran the experiments and drafted the paper. Personal validation and peer review are pending. Feedback on the proofs, implementation and related work is welcome via Issues.

## Browser audit and follow up experiment | December 2026

[Run the browser audit](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/#csv) or open public-audit/dist/index.html locally. The local file can run offline. Use deidentified predictions. Columns are id,label, then one column per system. The browser uses the Progress heuristic. For an exact plan use plan.py. If a reviewer corrects a label, edit the CSV and rerun with verified IDs. No part of the interface estimates how many labels are wrong.

[Read the new experiment](replication/REPORT.md). This separately scripted synthetic test was performed by Codex for Muhammad Ahmad. It is not independent human verification. It supplements the original paper and does not change its results.

To check the browser implementation after installing the Python dependencies and Node 20 or newer, run python csv-tests/reference.py from this directory.
