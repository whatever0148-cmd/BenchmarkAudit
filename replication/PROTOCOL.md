# Protocol written before the first run

How many test labels must be confirmed unchanged to preserve the unique accuracy leader if up to k other labels change arbitrarily? Ties count as failure. Predictions stay fixed. Compare audit.exact with extra.progress at equal cost per label.

For seeds 100 through 129, use sklearn make_classification with 600 rows, 16 features, 8 informative, 3 redundant, 4 classes, 2 clusters per class, class_sep=0.8 and flip_y=0.08. Use the seed for generation, stratified 60/40 train/test split and randomized models. Standardize using training data. Fit logistic regression (2000 iteration limit), RBF SVC, 7 nearest neighbors, Gaussian naive Bayes, a decision tree and a 100-tree random forest in that order. Keep other defaults and the returned test order.

Use all 240 test rows at k in {1,2,5,10}. Separately use the first 8 test rows per seed at k in {1,2}. Record tied leaders and exclude those rows from comparisons. On small cases, directly rescore every possible relabeling of up to k rows across four classes. Enumerate verification subsets by size until one blocks every tie or reversal. Require agreement with the exact minimum and check its returned subset. Require Progress count at least exact throughout. Stop on any failed check.

Primary summary across full tests with a unique leader and positive optimum is mean extra labels (Progress minus exact). Also report match rate, maximum gap, ties and zero optima. Retain all results. Treat repeated budgets as related descriptive comparisons. Repeat the run and compare CSV bytes.
