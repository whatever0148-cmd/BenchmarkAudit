# Benchmark Audit

**Muhammad Ahmad · Independent project · Working draft**

Which reference labels must be checked to protect an accuracy winner? In one simulated contest a single label change could erase the lead, but ruling out every tie required 139 confirmations.

[Interactive example](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/) · [Paper](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/BenchmarkAudit.pdf) · [Python code and results](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/BenchmarkAudit.zip)

## Reproduce the example

Install the dependencies in requirements.txt, then run `python plan.py example.csv 2`. Confirming C, D and E protects Atlas against both rivals if at most two unchecked labels are wrong. Any correction requires a fresh calculation. See the lab guide for the full experiment.

## Research status

Muhammad Ahmad initiated this independent project. OpenAI Codex developed the analysis, ran the experiments and drafted the paper. Personal validation and peer review are pending. Feedback on the proofs, implementation and related work is welcome via Issues.
