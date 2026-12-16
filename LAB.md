# Benchmark Audit | Student lab
Prepared for Muhammad Ahmad. Read BenchmarkAudit.pdf first. Start with the five rows on page 1. This independent working draft has not undergone peer review. The student review and AI disclosure on page 7 are part of this draft.

## Explain the idea in one minute
Imagine you mark an exam using an answer key. One question may have the wrong key. If two students chose the same answer, that question can never change who wins between them. If the leader alone chose the recorded answer, correcting the key could take one point away and give the other student one point. That is a two point swing. A good reviewer looks for questions that can change several comparisons at once.

The tool answers a conditional question. The reviewer must really check those labels, and you need separate evidence for a bound on remaining mistakes. Without that evidence, vary k and describe sensitivity. Never report a probability of correctness from this program.

## Five minute lab
1. In Terminal open the extracted project folder. After setup, use the commands below.
2. Compare the review list with page 1. Confirm C first. Now D and E remain.
3. In a copy of example.csv change C's label from 0 to 1, leave the predictions alone and run again with C trusted. The lead narrows from four to two, and A, B, D and E now all require checking. Work out why with a pencil.
4. Try k = 1 with the original file. Nobody can erase a four point lead in one change.

    .venv/bin/python plan.py example.csv 2
    .venv/bin/python plan.py example.csv 2 --trusted C
    .venv/bin/python plan.py example.csv 1

Use UTF8 CSV with unique nonempty id values, label and one column per system. All strings match exactly. Tied winners are rejected. Each run treats the current CSV as authoritative. Pass all completed IDs after --trusted only after recording their corrected values. k counts possible remaining errors. The program does not infer k. Solver time limit is 30 seconds per instance and a failure stops execution. The minimum refers to the additional checks under the confirmation assumption. Optimal lists may be nonunique.

## Reproduce from a clean extraction
Use Python 3.12.15. Versions recorded in requirements.txt reflect this machine. The solver and model defaults may differ in other environments. The archive omits third party data. The fetch script downloads only CIFAR 10H votes and counts from the Peterson repository and verifies both hashes. Run from the package root. Reproduction overwrites generated CSVs and PDF in that copy. Make a fresh copy to preserve originals.

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python fetch.py
    bash reproduce.sh

Results are in results/. The paper source uses markers for the diagram, computed tables and linked references. Edit paper.md, references.tsv and render.py together. Use python render.py to rebuild. Optional visual check with python inspect_pdf.py requires PyMuPDF. Results can be viewed without downloading any data. The CSV leader index starts at zero in the model order in run.py. For trees it is the bootstrap index. The initial and follow up tables show different experiments even where the dataset name repeats.

## Your contribution before sharing
1. Prove page 2 with a three class example in your own words. Show why a pair of wrong answers can still matter.
2. Have a supervisor check the graph reduction. Search for minimum sufficient explanations, scoring rule explanations and label robustness. Keep a dated comparison table and update the references. The search so far cannot establish priority.
3. Choose one new dataset and a model family yourself. Write down your hypothesis, budgets, tie policy and failure criterion before running. Compare all heuristics with the exact answer. Include tied cases and zero workloads in your notes.
4. A useful extension would measure actual rounds of review when an independent reviewer changes a label. Use licensed public data and keep an adjudication log. Compare with random review using the same error assumptions. This draft has no real review trial.
5. Discuss authorship and disclosure with your supervisor. Follow the rules of your institution and intended venue. Rewrite the parts you can defend, report your own work accurately and retain the AI contribution statement.
