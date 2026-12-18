# SLK × BITA — matched potential-to-realised transfer test (2026-12-13)

## Biological question and scope
Does functional variation in individual resource-use profiles predict the realized advantage of mixing the very same evolved lineages? The preceding PR 122 comparison (resource-specific sorting envelope versus best observed single clone) and the soil mixture endpoint are NOT interchangeable. Test the transfer within founding populations, conditional on preadaptation history; do not claim a general law from a single programme.

## Source and join
Padfield et al. 2020, DOI 10.1038/s41396-020-00755-3, author repository commit d66645c02e0b1b12ae9e8b7543a0070fe47a9d2f. Original resource-use CSV blob aa339a5c7fd2e4fccf721d800ec3d487ee7fa1c9, 14,912 rows; metadata CSV e6c845ddbbb06ca09161705e14d8ff10e8f9a06d, 102 rows. Complete line ranges and consistent blob IDs inspected; author scripts resource_use_analysis.R and final_abundance_analysis.R inspected. OD590 T4 and author 18-substrate set held fixed. Author excludes non-growing clones 33 and 45. Of 12 founding populations, WT-B6 lacks a matched mixture; WT-3 and WT-6 contain author-excluded components. Thus primary 9 populations (5 community, 4 isolated) each with all four matched component profiles, sensitivity 11 (5 community, 6 isolated) includes these two. Component identities of mixtures inferred from original design; no genotype-resolved mixture output. All outcomes are endpoint measures in one programme; no replicate-level pseudoreplication.

Define Q = mean_j max_i X_ij - max_i mean_j X_ij (OD envelope); relative Q=Q/G. Outcome y=log(Ymix/mean(Ysingle)) in soil, and absolute gain as sensitivity. Center predictor and outcome within preadaptation history; two-sided exact within-history label permutations (5!*4!=2880; 5!*6!=86400 for all). Leave-one-founding-population-out predictions compare history intercepts alone with adding a common within-history slope, no tuning. Assumes exchangeability within histories; not random intervention on Q. Max selection noise and cross-assay substrate mismatch remain. Inferences are post-source exploratory; multiple endpoints are diagnostic rather than independent discoveries.

## Executed original-row results (JavaScript)
| Predictor | primary centered r | exact p | history-only RMSE | + predictor RMSE |
|---|---:|---:|---:|---:|
| relative Q | -.2398884294 | .5465277778 | 1.5375864660 | 1.6777773561 |
| absolute Q | -.1907259311 | .5923611111 | 1.5375864660 | 1.6595412581 |
| VP mean pairwise distance | .2719993807 | .15625 | 1.5375864660 | 1.5728181741 |
| mean OD | -.1936305920 | .4256944444 | 1.5375864660 | 1.5577530721 |

All 11 sensitivity relative Q: r=-.2125418649, p=.5848148148, RMSE 1.4007202313 -> 1.5163840035. Primary leave-one-population r range [-.369685,.290865], not sign robust. T5 and T6 (same wells, not independent data), fixed T4 substrate set and primary four-component populations: relative Q r=-.066503 and -.290408; predictive RMSE 1.577597 and 1.679519. Absolute gain outcome, primary relative Q r=.079655, p=.845486, RMSE 1299163.54 -> 1467534.35 CFU/g; all 11 r=.100845, p=.796933. No positive predictive transfer supported; not an equivalence test or evidence that complementarity can never improve yield. Main primary prediction error increases by 9.12% in this small cohort. Realized soil density is not individual or lifetime fitness, and Q is neither ancestral compromise L nor measured recovery R. No division of OD by CFU or vice versa.

## Integration decision / five repository roles
| Module | Defensible role | Remaining evidence |
|---|---|---|
| SCH | show distinct causal task optima before labeling a conflict | matched task-specific performance and fitness |
| BALANCE | compare feasible optimized shared alternatives, including regulation and temporal allocation | resource-matched cost and lifetime output |
| BITA | distinguish observed morphotypes, resource sorting, realized mixtures and route availability | same-context task yields and partner-specific effects |
| SLK | compare fixed shared / plastic / temporal / split architectures on common budget and transmission scale | causal R,K, actual architecture alternative |
| PAYOFF | distinguish intrinsic payoff, rare invasion, frequency-dependent persistence, fixation | genotype-resolved reciprocal invasion and time series |

Potential-to-realized mismatch is the next biological hypothesis, not another pooled cross-metric meta-analysis. The current data motivate measuring access to relevant resources and partner effects, but do not identify these as mediators. One matched experiment should cross resource simultaneity/alternation, partner regime, and architecture (best feasible fixed generalist, plastic generalist, differentiated mixture with equal inoculum and matched resource budget); measure task-specific performance, total output, clone-resolved growth and reciprocal invasion. Stage-resolved outcomes must not be pooled as one causal effect. The independent nectar-routing Letter remains separate.

## Reproduction status
Original-source calculations completed in JavaScript in the current review, using the exact connector line ranges and metadata. Python replay added in analysis/padfield_matched_predictive_bridge_20261213.py; it imports the existing two source loaders and verifies their byte hashes when run. It encodes T4 and exclusion sensitivity, not T5/T6. CI status must be checked separately; this document does not claim new Python execution. Existing flagship/main/BITA submission not changed.
