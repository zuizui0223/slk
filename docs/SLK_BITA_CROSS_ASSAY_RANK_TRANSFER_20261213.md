# SLK × BITA — cross-assay rank transfer and mixture predictors (2026-12-13)

## Question
Does performance of component clones in a separate assay, or their between-clone fitness heterogeneity, explain realized mixture performance after the resource-sorting predictor failed? This is a bounded follow-up on one experimental programme, not a new independent replication or a causal test of competitive interactions.

## Source and identification
Padfield et al. 2020, ISME Journal, DOI 10.1038/s41396-020-00755-3; author GitHub repository pinned commit d66645c02e0b1b12ae9e8b7543a0070fe47a9d2f, metadata.csv blob e6c845ddbbb06ca09161705e14d8ff10e8f9a06d, resource_use_data.csv blob aa339a5c7fd2e4fccf721d800ec3d487ee7fa1c9. Source rows re-read in this review. The published experiment separates pre-adaptation, per-clone phenotypic assays, and a six-week soil experiment with resident community. The source figure labels relative fitness; metadata records a field called fitness, whose exact calculation and reference competitor were not verified in this review. Retain the field without transformation; do not treat it as an evolved-clone pairwise selection coefficient or fit an interaction matrix. Final CFU/g is an endpoint density, not lifetime or relative fitness.

48 individual-clone metadata records in 12 independent founding populations (4 each). The source-author T4 OD590 substrate and exclusion rule yields 45 matched clones; IDs 33 and 45 excluded per source R script, ID 24 absent. Join by clone ID, original population and history; all 18 substrate values present for retained clones. Retain zero CFU/g for ranks, not as demonstrated biological extinction. The author's script is the operational authority for the OD filter, not an assertion of identical prose/code treatment. Eleven same-population 4-clone mixture records; WT-B6 missing. No genotype-specific abundance in mixtures.

## Executed calculations
Rank transfer: mean within-population Kendall tau-a, equal population weights. Exact permutation of labels within each population (convolution of integer score distributions, not treating six pair comparisons as independent). Two-sided null of exchangeable rankings; no evidence of systematic inverse rankings inferred from negative estimates. Best-observed clone matches are descriptive and affected by measurement noise and available clone counts.

| Predictor vs target | n clones | n populations | Mean tau-a | Exact p | Top clone match |
|---|---:|---:|---:|---:|---:|
| source fitness vs soil CFU/g | 48 | 12 | -0.0833333 | .6254668092 | 3/12 |
| source fitness vs soil CFU/g, matched | 45 | 12 | -0.0555556 | .7874404905 | 4/12 |
| mean OD vs soil CFU/g, matched | 45 | 12 | .2222222 | .1753386092 | 5/12 |
| mean OD vs source fitness, matched | 45 | 12 | .1666667 | .3215228177 | 6/12 |

Full rank permutation reference 24^12; matched reference 24^9 * 6^3. History-specific estimates for fitness vs soil: isolated +.1111, community -.2778, descriptive; not a tested history interaction. Top-match null expectation is 1/4 when four clones are exchangeable, so 3/12 is not a demonstrated deficit. These are correlated measurements, not independent replications.

Mixture predictions: add either mean or sample SD of component source fitness to a history-only model; center predictor and log(mix CFU / arithmetic mean individual CFU) by history and test using exact within-history permutations; leave one founding population out of training. No selection of a best predictor based on in-sample correlation.

| Cohort | Predictor | Within-history r | Exact p | History-only RMSE | Added RMSE |
|---|---|---:|---:|---:|---:|
| All 11 | mean fitness | -.07354 | .80862 | 1.40072 | 1.44401 |
| All 11 | SD fitness | .30555 | .44719 | 1.40072 | 1.53149 |
| Same 9 as OD primary | mean fitness | -.20185 | .62569 | 1.53759 | 1.55532 |
| Same 9 as OD primary | SD fitness | .28500 | .49063 | 1.53759 | 1.70477 |
| Omit low-output WT-B5 | SD fitness | -.12055 | .79219 | .53714 | .64931 |

Full 11 SD effect leave-one-population r range [-.12055,.55971], sign unstable. Absolute gain sensitivity full 11 SD r=.19768, p=.68243; full 11 mean r=.00446, p=.99394. Separate final mixture density and single-mean density analyses saved as diagnostics. The 9-population mean-fitness model modestly improves *log mixture density* RMSE (1.44421 to 1.38425), not the primary relative mixing response, and lacks a significant association (p=.48958); no promotion. No multiplicity correction or representative study inference; all tests are exploratory and strongly related.

## Consequence for integration
The existing OD sorting opportunity and source-fitness summaries do not transfer predictively to the realized mixture gain in this dataset. This does NOT identify why; small n, independent measurement contexts, assay noise, density dependence, different resource weighting and unobserved realized genotype frequencies remain plausible. Do not interpret the source-fitness dispersion as the competition coefficient of PAYOFF. The data establish a measurement/transfer boundary for the proposed mechanism, not a biological law or evidence of absence of specialization.

Stop post-hoc predictor expansion within Padfield. For SLK, maintain distinct estimands: task-level profiles, feasible collective output, genotype-specific frequency change. A new independent programme with (i) matched component monocultures, (ii) actual mixtures on the same resources and effort, (iii) genotype-resolved abundance/frequencies, and (iv) partner/resource manipulation is the next evidence gate. If only one of these is observed, record it separately. Compare feasible generalist and plastic alternatives on the same transmission scale before estimating R-K. No manuscript promotion or claim of independent replication.

## Reproduction status
The original-row rank convolution and group prediction calculations were executed in JavaScript in this review. Python replay is analysis/padfield_cross_assay_rank_bridge_20261213.py, with numeric anchor assertions, using existing pinned-byte loaders. Dedicated CI updated to run this replay. Check workflow status independently; no claim of remote success in this receipt itself.
