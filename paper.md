# Which labels protect a benchmark winner?
## Minimum review sets for accuracy rankings under bounded label changes

Muhammad Ahmad   /   Independent project   /   Working draft
AI assistance disclosed on page 7. Independent validation pending.

### Abstract
One answer can decide a contest. Which answer should a reviewer check? In a simulation on 10,000 images, the leading voting panel finished two points ahead. On 139 images, the leader agreed with the answer key and its closest rival did not. Changing any one of those labels to the rival’s answer would take a point from the leader and give one to the rival. To rule out a tie from a single error, a reviewer must check all 139.

For fixed predictions, we ask how few labels a reviewer must confirm to keep the winner strictly ahead if up to k other labels change. We give an exact test for a proposed list. Finding a shortest list is easy for k = 1. For every fixed k ≥ 2, the decision problem is NP complete. An integer program finds the minimum. A faster rule, Progress, favors checks that help several rivals at once. It matched the minimum in 170 of 172 initial cases and 136 of 156 follow up cases. The cases share data. These counts cannot predict how often the rule will succeed on a new benchmark.

### One decision, three checks
Atlas answers all five questions correctly. Birch misses A, C, D and E. Cedar misses B, C, D and E. If two of Birch’s misses turn out to be errors in the key, Birch ties Atlas. Even against Birch alone, we must confirm three of its four misses. Which three? Choose C, D and E. Cedar missed them too, so the same three checks protect both leads.

If the reviewer confirms C, only D and E remain. But suppose the key for C changes from 0 to 1. Atlas now leads 4 to 2 against each rival. Even with only one possible error left, all four remaining labels need review. A can give Birch a tie, B can give Cedar a tie, and D or E can give both a tie. A correction can make the review list longer.

@diagram

> What the result means | If all selected labels are confirmed and at most k unchecked labels are wrong, the reported winner stays strictly ahead. No experiment here establishes that either condition holds in deployment.

Codex developed the analysis, ran the experiments and drafted the manuscript for Muhammad Ahmad. This is preliminary work. See page 7 for contributions.
---
# From label changes to lost margin
### 1   The decision to certify
Let n examples have recorded labels y and fixed categorical predictions from m systems. Each correct prediction earns one point. Write w for the unique current winner. For each rival j, let d_j be the winner’s score minus the rival’s score. A tie counts as failure. Every review costs one unit. A set S is sufficient if w wins strictly for every relabeling that agrees with y on S and changes at most k other rows. We minimize |S|. A previously tied leaderboard has no unique winner to certify.

Assume each unchecked label can take any class, with no coupling beyond the total number of changes. Models are never retrained. For row i write h_i for the winner’s correctness indicator and g_ij for the rival’s. Define the maximum reduction in their margin on this row by
> a_ij = 1[p_iw ≠ p_ij] × (1 + h_i − g_ij).

If predictions coincide, their scores always move together. Otherwise changing the reference to the rival’s prediction makes the contribution −1, its smallest value. The reduction is two when only w is correct, one when both are wrong and zero when only j is correct. The last case needs no change.

### Proposition 1   Exact residual test
For a given rival, let u and v count unchecked rows with damage two and one respectively. The greatest possible loss of margin is
> L_j(S) = min(2k, k + u, 2u + v).     S suffices exactly when every L_j(S) < d_j.

Proof. Choose up to k positive contributions, taking twos first. If k ≤ u the sum is 2k. If u < k ≤ u + v it is k + u. Otherwise all damage is available. Each bound is attained because row labels can be changed separately. A single rival reaching a tie defeats the guarantee, so its worst relabeling need not help any other rival. This proves both directions.

### Why the nearest rival may mislead
Suppose one rival trails by one with one disagreement, while another trails by two with two different disagreements. If the winner gets all three rows right, verifying the first disagreement protects only the closest rival. With k = 1 either of the other two rows can still cause a tie. A leaderboard audit must include both rivals.

### A sharp jump
If d_j > 2k, that rival needs no checks. At d_j = 2k, it suffices and is necessary to leave at most k − 1 twos. With U initial twos this costs U − k + 1 checks for that rival. In the image panel run with seed 16, d = 2 and U = 139 for the sole threat. Moving from k = 0 to 1 changes the minimum from zero to 139.
---
# Why the second error matters
### 2   A complexity boundary
For k = 1, take the union of all rows with damage at least the corresponding margin for some rival. Every such row is individually capable of erasing a lead. All are mandatory and their union suffices. The computation takes O(nm) time.

### Theorem 2   Two errors already suffice for hardness
Given an integer b, deciding whether there exists a sufficient set of at most b rows is NP complete for fixed k = 2, even for binary labels, a perfect leader and rivals all four points behind. The number of systems is part of the input.

Proof. Proposition 1 verifies a candidate in polynomial time. Reduce from Vertex Cover [7] on a simple graph with at least one edge. Create a row per vertex and two common rows called anchors. Every reference and every winner prediction is zero. For each edge, a rival predicts one exactly on its endpoints and both anchors. Each rival has four twos. Leaving any two of its four rows unchecked permits a tie.

Let α be the maximum independent set size and I the number of isolated vertices. If both anchors are checked, the unchecked vertices must form an independent set, and any such set works. If one anchor is unchecked, only isolated vertices can remain unchecked, giving at most 1 + I ≤ α unchecked rows because the graph has an edge. Leaving both anchors unchecked fails. The largest unchecked set therefore has size α. The minimum review count is |V| + 2 − α, exactly two plus the minimum vertex cover size. Increase the input cover bound by two to complete the reduction.

### Implication for scale
For a fixed number r of vulnerable rivals there are at most 3 raised to r different damage vectors. Trying all counts per group therefore gives a polynomial algorithm in n for fixed r, though with an impractically large exponent. The reduction relies on allowing r to grow.

### 3   Computing the minimum
Drop rivals already safe. Group rows with identical damage vectors across the remaining rivals. For group t of size c_t choose an integer x_t between zero and c_t to check. Minimize the sum of x_t. Compute u_j and v_j by summing c_t − x_t over groups of the corresponding damage. With U_j and V_j denoting initial counts, use one binary z_j per rival.

> u_j ≤ d_j − 1 − k + z_j max(0, U_j + k − d_j + 1)
> 2u_j + v_j ≤ d_j − 1 + (1 − z_j) max(0, 2U_j + V_j − d_j + 1)

Each binary enforces one branch of Proposition 1 and relaxes the other to at least its initial bound. Group members are interchangeable. The solver requests zero relative gap and checks the returned set against the uncompressed active rows [8].
---
# A shortcut that counts useful checks
### 4   How many checks does one rival still need?
Write q(u,v,d,k) for the single rival minimum from the remaining rows. It is zero if d > 2k. Otherwise there are two ways to meet the residual test. To satisfy k + u < d, remove A = max(0, u + k − d + 1) twos. Set A to infinity if d ≤ k. To satisfy 2u + v < d, remove at least E units of damage, taking twos first.

> E = max(0, 2u + v − d + 1)      B = max(⌈E / 2⌉, E − u)      q = min(A, B)

The first term in B counts removals at two units each. The second accounts for running out of twos. Removing any one row can reduce q by at most one, since that row followed by a new optimal list was already a possible plan.

### Progress rule
For every available row, count how many rivals would have smaller q after checking it. Choose a row maximizing that count. Break ties by summed damage against vulnerable rivals, then by input order. Update counts and repeat until every q is zero. With counts cached, a direct scan takes O(nm) per step.

Some row always advances at least one unfinished rival, since a first row of any minimum single rival list does so. Thus the method uses at most the initial sum of q values. The maximum q is a lower bound on the joint optimum. This gives a factor of at most the number of vulnerable rivals when the optimum is positive. The bound can be loose. At k = 1 only mandatory rows advance a rival, so the rule is exact.

### Why summing damage can fail
Consider six binary examples that the winner gets right. Each of three rivals misses its own disjoint pair. Add M examples with true class zero where the winner predicts one and all rivals predict two. The full example uses three classes. Every margin is two. With k = 1 all six original rows are mandatory and no added row can tie the leader.

A greedy rule summing damage over vulnerable rivals scores each added example three and each mandatory example two. It spends M + 6 checks versus six, an unbounded ratio. The progress rule ignores all M distractions. This constructed failure does not establish a typical advantage in data.

### A case where Progress also fails
Use the graph from Theorem 2 with a center touching three middle vertices, each with a private leaf. Progress first checks the anchors, since each helps six rivals. It then chooses the center, helping three, and still needs one check for each leaf edge. That costs six. Checking the anchors and all three middle vertices costs five, which is optimal because the three leaf edges are disjoint. This example is included in the tests.
---
# What the experiments found
### 5   Initial comparisons
For each dataset we used seeds 0 through 19. Digits and Wine [6] used stratified halves with 899 and 89 test rows. We standardized from training data and compared radial and linear support vector classifiers, logistic regression, nearest neighbors with three and seven neighbors, random forest, extremely randomized trees and a decision tree. Both ensembles used 80 trees. Seven Digits and ten Wine splits tied for first and were excluded at every budget.

For CIFAR 10H [5], we shuffled normal responses per image and formed eight disjoint triples from the first 24 votes. A majority chose the class, with the first draw breaking a three way tie. Each panel column is a simulated system, with membership varying by image. These are human votes, separate from the trained classifier experiments. All 20 runs had unique leaders.

@main

N counts unique leaders. Pos counts cases requiring checks. All other columns sum review counts except Hit, the number of runs where Progress matched Opt. LB sums the largest individual requirement per run. Union merges independently optimal lists. Reuse processes smallest margins first, crediting earlier checks. Both take highest damage first and break row ties by input order. Pool sums damage dynamically. Opt solves the integer program.

### Reading the totals
At k = 10 on Digits, joint planning saved 141 of 617 checks against Union (22.9%), 62 against Reuse and seven against Pool. Progress used one more than Opt. Across the initial table, it matched Opt in 128 of 130 positive cases. The large panel rows dominate pooled counts. Each budget reuses the same predictions, so totals represent alternative plans, not distinct people or realized savings.
---
# Where the shortcut breaks
### 6   A harder follow up
We devised Progress after inspecting the initial comparisons. We then fixed a second test with 16 individual decision trees, each trained on a bootstrap draw from the training half, using seeds 100 through 129 and no scaling. The Wisconsin breast cancer dataset [6] supplies a binary task with 285 test rows. Digits supplies a multiclass task. Seven binary splits and one Digits split tied. This is an algorithm test with public data. No clinical conclusions follow.

@follow

Progress matched the optimum on 136 of 156 runs including 20 zero cost runs. It spent 24 extra checks in total. On the binary task at k = 10 it matched only eight of 23, spending 957 checks versus 938. For binary predictions a disagreement necessarily has a correct side, so v = 0. Every remaining two advances an unsafe rival. Progress and Pool then have identical choices. The shortcut’s advantage over Pool here comes entirely from the multiclass task.

### Row order
Across 100 random reorderings of the 13 initial Digits splits at k = 10, total checks ranged from 590 to 633 for Union, 524 to 554 for Reuse, 479 to 486 for Pool and 476 to 479 for Progress. The optimum stays at 476 because row permutations preserve feasibility.

### 7   A stress test of the confirmation assumption
The CIFAR 10H raw archive contains 514,200 normal trials. The released count matrix totals 511,000. We found 3,136 differing image and class cells. We do not infer why. Repeating the panel construction from expanded aggregate counts gave 19 unique leaders. At k = 1, 2, 5 and 10, minimum totals were 872, 1,919, 5,003 and 8,326. Vote ordering and draws also changed, so this comparison does not isolate filtering.

On the raw runs we used the unused votes after position 24 as a proxy reviewer. A disagreement required the original label to fall strictly below the plurality. Across seeds, 68 to 84 images disagreed. All 47 positive panel plans across budgets contained a disagreement. At seed 9 and k = 1, 30 of 262 selected labels disagreed. Plurality is not truth, and another optimal list could differ.

> The lists measure sensitivity. A real correction can change the leader. Update the labels, preserve any trusted rows and solve again before reporting a guarantee.
---
# Interpretation and prior work
### 8   Scope of the contribution
Label errors can alter benchmark comparisons [1]. Budgeted uncertainty already uses ordered losses [2]. Distance restricted explanations ask which inputs must stay fixed for a decision to persist [3]. Explanations of voting outcomes address related questions for scoring rules [4]. Here the decision is the accuracy winner, the features are reference labels and a single change can affect multiple scores. The guarantee concerns the smallest number of fixed labels within a Hamming ball.

The proposed contribution is the specialized damage formula, the one versus two error complexity boundary, a grouped solver and a comparison with an inexpensive progress rule. The literature search was targeted and incomplete. Independent review should check for equivalent results under other terminology, particularly minimum explanations and robust voting. No claim of historical priority is made.

### Limitations and verification
The audit assumes perfect reviews, equal costs, a fixed test set, fixed predictions and an externally justified k. It supplies no confidence level. Neither model generalization nor annotation uncertainty is bounded. Input order can change heuristic lists. Larger problems may exceed the solver time limit. A numerical optimum is subject to solver tolerances.

The single rival formula passed 20,736 checks against direct removal. The verification script enumerated every review subset and every allowed relabeling on 324 random instances with a unique leader among 550 draws of two to seven rows. It also checked all 71 nonempty labeled simple graphs on two through four vertices and four sizes of the greedy counterexample. These checks support the implementation. The proofs carry the general claims.

### Contributions and status
Muhammad Ahmad initiated the project, reviewed and edited the draft and supplied a technical review proposing the multiclass example and LP variant. OpenAI Codex proposed the original question, developed arguments and code, adapted the review, ran the experiments and drafted the manuscript. Independent verification and peer review remain open.

@refs
---
# Appendix   Beyond two changes
### A   Hardness for every fixed k ≥ 2
Extend Theorem 2 by using k common anchors and k − 2 private rows for each edge, in addition to the vertex rows. Each rival misses the anchors, its two endpoints and its own private rows. Its margin is 2k. At most k − 1 of these 2k rows may remain unchecked. Let m denote the edge count here. The largest unchecked set has size (k − 2)m + α.

For the lower bound leave all private rows and a maximum independent set unchecked. For the upper bound first suppose all anchors are checked. If S is the set of unchecked vertices, each edge internal to S forces at least one private check. For k = 2 an internal edge is impossible. Removing one endpoint of each internal edge yields an independent set, so |S| minus the internal edge count is at most α. Adding unchecked private rows gives the claimed bound.

If t ≥ 1 anchors remain unchecked, each edge has room for at most k − 1 − t unchecked private rows and endpoints combined. Sum over edges. Every unchecked nonisolated vertex counts at least once. Adding the anchors and at most I isolated vertices gives t + (k − 1 − t)m + I ≤ (k − 2)m + α since m ≥ 1 and 1 + I ≤ α. Subtracting from the total row count gives k plus the vertex cover number. The script checked 497 graph and budget pairs for k from 2 through 8.

### B   Binary Progress can lose a logarithmic factor
With two classes and d ≤ 2k each rival needs max(0, u − floor((d − 1)/2)) checks. Each unchecked two helps that rival while it has unmet demand. This is greedy multicover. Let Q be total initial demand and b > 0 the optimum. At residual demand R, the original optimal rows still available jointly meet all remaining demands. Their summed individual gains are at least R. Progress therefore removes at least R/b units per step. Charging each unit at most b/R bounds the cost by b times the Qth harmonic number, following the classical covering argument [9].

For a lower bound use Theorem 2 with r ≥ 2 left vertices. At each level i from r down to 1, add floor(r/i) right vertices, each touching a disjoint group of i left vertices within that level. Order the rows as anchors, right vertices in descending levels, then left vertices. The anchors go first. At level i each left degree remaining is at most i, so ties favor the right side. Progress checks every right vertex. The left side is a minimum cover by the level one matching.

> At r = 64, Progress used 282 checks. The optimum is 66. The ratio grows without bound because the sum of floor(r/i) is at least r times the rth harmonic number minus r.
---
# When two weak checks work together
### C   A three class example with a linear gap
Let k = 2 and take r ≥ 2 rivals. All r + 4 labels are zero. On two shared rows the leader predicts 0 and all rivals predict 1. On two more shared rows the leader predicts 1 and all rivals predict 2. Finally, give each rival one private row where it alone predicts 1 and everyone else predicts 0.

The leader gets r + 2 answers right. Each rival gets r − 1 right. Against any rival the margin is three, with three rows of damage two and two rows of damage one.

### Why Progress spends r + 2 checks
For each rival, the minimum individual demand starts at three. Each of the first two shared rows lowers every rival’s demand by one. A private row helps just one rival. Neither of the shared rows of damage one lowers any demand on its own. Progress therefore checks both shared rows of damage two first.

Each rival now has one private two and the same two shared ones. Removing a single one still leaves a possible loss of three, enough to tie. Removing the private two leaves a loss of two. Progress checks every private row.

### Why four checks suffice and three cannot
Confirm all four shared rows. The only remaining loss against any rival is two. Conversely, a list of length three would have to meet each rival’s demand of three using only rows that affect every rival. Those rows are shared. Any three shared checks leave at least one shared row and a private two for each rival. Their combined loss is at least three. Thus the minimum is four.

> With 64 rivals, Progress used 66 checks and the exact solver used four. The ratio (r + 2)/4 grows linearly. The binary logarithmic bound in Appendix B cannot extend to this setting.

The two shared ones have no individual gain at the critical step, yet together they finish every comparison. This explains why the greedy proof for binary predictions breaks down. We reproduced the counts for r = 2, 4, 8, 16, 32 and 64.
---
# A second way to choose checks
### D   Use a linear relaxation to guide selection
LP Progress groups identical rows. It relaxes the integer program on page 3 by allowing fractional group counts and branch variables. For each rival, at least q rows with positive damage must be checked. This inequality alone suffices for a column of zeros and twos. For other columns we keep the weighted constraint whenever the margin is at most k, since the alternative bound k + u cannot certify a strict lead there.

After each solve, commit the whole units of each group count. If none are available, take one row from the group with the largest fraction of its remaining rows selected. Break ties by Progress gain, then group order. Recompute the actual demands after every step. Whole row counts can coexist with fractional branch variables. We check the final residual loss directly.

### Matched comparisons
We reused the two tree datasets from the follow up and a separate four class synthetic experiment. We excluded tied leaders. A match means the same review count as the exact solver. Different rows may achieve it.

> Binary trees   |   Progress matched 50 of 69. LP Progress matched 69 of 69 and saved 23 checks in total.
> Digits trees   |   Progress matched 86 of 87. LP Progress matched 37 of 87 and cost 1,292 extra checks relative to Progress.
> Synthetic   |   Progress matched 108 of 108. LP Progress matched 92 of 108 and cost 118 extra checks relative to Progress.

On the six constructed cases from Appendix C, LP Progress always used four checks. Its rounded initial lower bound was only three. These six cases are separate from the 264 comparisons above.

### What to use
After seeing these results, we compared the smaller of the two feasible counts with the exact minimum. It matched in 263 of 264 comparisons and missed once on Digits (seed 119, k = 10). The exact count was 466, Progress used 467 and LP Progress used 486. This retrospective choice requires running both methods. The experiments share data, include zero cost cases and cannot establish a future success probability.

For exact planning, use the integer solver. The experimental scripts compare counts only. Run compare_lp.py to reproduce the comparison. The file lp-results.csv includes timings and both lower bounds.
