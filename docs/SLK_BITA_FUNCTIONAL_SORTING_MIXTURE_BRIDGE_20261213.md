# SLK × BITA — functional sorting, realised mixture output and evolutionary maintenance
Date: 2026-12-13. Exploratory companion, not a revision to the flagship manuscript.

## Organismal question
When co-evolution changes phenotypic diversity, does it change the benefit of functional specialization, or only the performance/relative abundance of available variants? Distinguish (1) trait differentiation, (2) resource-specific performance reordering, (3) feasible realized collective output, (4) individual rare invasion, and (5) persistence. These are different estimands, not interchangeable observations of one causal chain.

## Original-data computation completed in this review
Padfield et al. 2020, ISME Journal, DOI 10.1038/s41396-020-00755-3. Author repository padpadpadpad/Padfield_2020_ISME_preadaptation_diversity_effect, commit d66645c02e0b1b12ae9e8b7543a0070fe47a9d2f; dataset DOI 10.5281/zenodo.4155150.
- data/resource_use_data.csv Git blob aa339a5c7fd2e4fccf721d800ec3d487ee7fa1c9: all 14,912 original data rows fetched in 8 line ranges with consistent blob ID, 1,664 OD590 T4 rows, exclusions 33/45 and mean >.05 substrate selection as in BITA V11 (45 evolved clones, 18 substrates, 6+6 original evolutionary populations). Reproduced V11 VP means .4048130558/.4798378290.
- data/metadata.csv Git blob e6c845ddbbb06ca09161705e14d8ff10e8f9a06d: 102 original rows; 48 individual-clone assays, 11 same-founding-population four-clone assays, missing mixture WT-B6. The original design states total initial density was normalized. The second assay placed both histories in soil with a resident community for 6 weeks. Original author reported no overall density difference between evolved diversity treatments (Fig. 7); the within-founding-population matched contrasts below are new exploratory calculations, not replication of a second independent research programme.

## A. Potential sorting gain (OD scale, equal substrate weights)
For resource matrix X (clones by substrates), M=mean(X), G=max_i mean_j Xij, O=mean_j max_i Xij, Q=O-G. M <= G <= O algebraically. Q=0 under identical clone ranking with a shared best clone; Q>0 is sample-level scope for choosing a different clone by resource. This is an optimistic linear independent-resource allocation envelope, not biological upper bound under synergistic growth, not ancestral compromise L, not SLK recoverable fitness R. A common environment-sensitive generalist could also realize such a profile. Max-selection noise can inflate Q. No measured sorting or mixture performance is inferred from this calculation.

All 3-clone subsets within a population averaged equally before group contrasts. Six evolutionary populations per history; 924 possible 6/6 label allocations, two-sided permutation reference under exchangeability. No technical measurements treated as independent.
| Metric | isolated history | community history | p |
|---|---:|---:|---:|
| M | .7503533951 | .5725277778 | .00216450 |
| G | .7755162037 | .5988564815 | .00216450 |
| O | .8104629630 | .6225208333 | .00216450 |
| Q | .0349467593 | .0236643519 | .11255411 |
| mean Q/G | .0453194442 | .0398019684 | .58874459 |
Including excluded clones with fixed substrate set: mean Q/G .0414370897 vs .0398019684, p=.88095238.
Only one ancestral stock; no replicated ancestral evolution comparison. These outcomes were examined post-source, not confirmatory. The non-significant contrasts are not equivalence tests.

## B. Realised mixture output (separate assay; final CFU/g soil)
Matched by source evolutionary population and history, 4_related_clones vs the four individual_clone microcosms. Single-clone CFU of zero for sample 45 retained in arithmetic mean (possible nondetection); omit WT-6 in sensitivity. WT-B6 absent as a mixture, not imputed. Each population is one unit, not 55 independent observations. The best single observation is upward-selected and unreplicated; 0/11 beating it is descriptive, not a proof that mixing cannot benefit growth.
Define Ymix, Ybar=(sum four single endpoint densities)/4, Ymax=max single density, q=Ymix/Ybar, A=Ymix-Ybar. Ybar is a comparison benchmark, not a mechanistic density-dependent null. Actual four-clone composition inferred from author design, not sequenced mixture identity.
| Population | history | Ymix | Ybar | Ymax | q |
|---|---|---:|---:|---:|---:|
| WT-1 | isolated | 3048000 | 2110200 | 3288000 | 1.444413 |
| WT-2 | isolated | 1848000 | 1920000 | 4152000 | .962500 |
| WT-3 | isolated | 2544000 | 1638000 | 3024000 | 1.553114 |
| WT-4 | isolated | 984000 | 948000 | 1848000 | 1.037975 |
| WT-5 | isolated | 1368000 | 1326000 | 2736000 | 1.031674 |
| WT-6 | isolated | 648000 | 828000 | 1920000 | .782609 |
| WT-B1 | community | 384000 | 1645200 | 2880000 | .233406 |
| WT-B2 | community | 1872000 | 1591200 | 3408000 | 1.176471 |
| WT-B3 | community | 1824000 | 4500000 | 9840000 | .405333 |
| WT-B4 | community | 1296000 | 2700000 | 5280000 | .480000 |
| WT-B5 | community | 36000 | 3690000 | 6840000 | .009756 |

5/11 mixtures exceed arithmetic mean (4/6 isolated, 1/5 community); 0/11 exceed observed maximum. Equal-population mean q 1.1353806654 vs .4609932584. Difference community-minus-isolated -.6743874070, exact two-sided 5/6 label reference p=.02380952 (462 allocations); leave-one-population differences [-.85325674,-.56157812]; omit WT-B5 p=.05238095; omit WT-6 p=.03174603. Log ratio difference -1.6107125165, p=.01082251 (influenced by WT-B5).
Absolute increment A: +278300 vs -1742880 CFU/g; difference -2021180, p=.01082251; omit WT-B5 difference -1543400, p=.02380952. However group Ybar itself differs (1461700 vs 2825280; reference p=.03896104), while mixture density alone does not establish a history effect (1740000 vs 1082400; p=.25324675). Thus neither the ratio nor subtraction establishes a specific cooperation or competition mechanism; baseline performance, inoculum dose responses and density dependence are plausible. No causal promotion, missingness or multiplicity adjustment, equivalence, life-cycle fitness, genotype frequencies, or NFDS inference. One independent programme, two assay stages; no pooling of their scales.

## C. Independent stage boundary from prior art
Al-Tameemi & Rodríguez-Verdugo 2024 (DOI 10.1128/msystems.01053-24) report cross-feeder-associated morphotype maintenance, but their reciprocal invasion assay on two evolved genotypes from one replicate did not support the proposed NFDS mechanism. Persistence is not proof of mutual invasibility; this is already published biological evidence, not an SLK discovery. Rueffler et al. 2012 (10.1073/pnas.1110521109) already theorized functional specialization and division of labor. A flagship contribution must go beyond the generic claim that task specialization can improve performance.

## D. Integration decision
Use SLK V4 as host; retain SCH contextual-vs-pure optimum gate, BALANCE matched optimized shared/differentiated comparison, BITA routing mechanisms and experimental-evolution provenance, PAYOFF local/rare invasion/fixation/occupancy. Separate static shared, reversible plastic, temporal allocation, structurally differentiated, and interindividual mixtures: compare viable alternatives at matched effort on one reproductive or transmission scale before declaring a value gap. For this microbial case, only observed phenotype matrix and independent density endpoints are licensed; R, K, Phi and invasion remain unidentified. Do not relabel Q (OD) or A (CFU/g) as fitness-scale architecture payoffs. Retain BITA nectar-routing Letter separately; its ecological route result cannot prove functional conflict.
Next decisive experiment/reanalysis: within independently founded populations, replicated genotype-specific yields with the same ancestral/generalist baseline, equal total inoculum, genotype-resolved mixtures under independently varied simultaneous vs alternating resources and community exposure; measure actual mixed yield vs feasible best single and plastic control, plus reciprocal invasion over relevant partner and resource regimes. This distinguishes potential performance complementarity from realized group gain and individual selective eligibility. No further cross-outcome pooled effect until comparable independent studies exist.

## Reproduction and status
Original-data calculations were executed in JavaScript during this review using the pinned connector responses; the two Python scripts added to this branch encode the same calculations and cross-check anchors. The new Python files have not yet been executed against downloaded original bytes or through GitHub Actions. The script checks raw blob hashes when run. Existing BITA V11 remains independent of this companion. No main, active manuscripts or external submission changes.
