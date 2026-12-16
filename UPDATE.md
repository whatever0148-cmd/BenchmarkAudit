## Browser audit and follow up experiment | December 2026

[Run the browser audit](https://benchmark-audit-ahmad.plaindawn65.chatgpt.site/#csv) or open public-audit/dist/index.html locally. The local file can run offline. Use deidentified predictions. Columns are id,label, then one column per system. The browser uses the Progress heuristic. For an exact plan use plan.py. If a reviewer corrects a label, edit the CSV and rerun with verified IDs. No part of the interface estimates how many labels are wrong.

[Read the new experiment](replication/REPORT.md). This separately scripted synthetic test was performed by Codex for Muhammad Ahmad. It is not independent human verification. It supplements the original paper and does not change its results.

To check the browser implementation after installing the Python dependencies and Node 20 or newer, run python csv-tests/reference.py from this directory.
