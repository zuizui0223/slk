# SLK × BITA — independent compost evolution experiment: sorting opportunity versus local performance

2026-12-13. Exploratory external-programme test, not a flagship revision. The prior Padfield series is frozen. Saxer & Travisano 2016 (10.1111/evo.12841) was considered first, but the Dryad 10.5061/dryad.1pf8t landing page now requires login for file download, and the public file link could not be retrieved in this review. No new Saxer numeric result is asserted.

## Source and design
van Houte et al. (2021), Journal of Evolutionary Biology 34:246–255, DOI 10.1111/jeb.13722; archived code and data DOI 10.5281/zenodo.4155300. Original experimental programme separate from Padfield et al. 2020, though focal strain and some authors overlap. Source is the author release https://github.com/padpadpadpad/vanHoute_et_al_2020_JEB/tree/v1.0 (Zenodo's linked release). Read all three source CSVs and source R scripts before computation.

| Original CSV | rows | Git blob |
|---|---:|---|
| biolog_plate_data.csv | 120 | 1762e616ddfecc8d08049da76a5faaf084207282 |
| relative_fitness_analysis.csv | 24 | 0f947b9c96868a9b193368873ac9bb6228cf1862 |
| abundance_analysis.csv | 12 | 084849080d1013b38480ace84fa60c423af10e8a |

Six independently propagated populations per evolution environment (static compost S, compost-water mixed M); ten clone profiles per population. Trim whitespace and fill blank treatment/replicate cells downward, including the whitespace-only continuation in M2. Retain author script's 92 substrate columns (exclude 21,37,63,76 and require OD >=0.1 across all retained clones). Fixed all-96 sensitivity. Join by source treatment and replicate, assert uniqueness, ten distinct clone IDs, two competition environments and one abundance record for every population. The source competition experiment compared evolved populations with a marked ancestral reference, not a direct competition between evolved S and M genotypes. Calculate relative fitness from source initial/final white frequencies exactly as author script, verify against source counts. Density refers to end of evolution, not to a matched specialist-mixture intervention. The original regimes also differ in compost mass (25 g vs 3 g), water, temperature and shaking, so neither density nor adaptation effects isolate spatial heterogeneity alone.

## Estimands
For population's clone-by-resource assay matrix X, M = mean X, G = max_i mean_j Xij, O = mean_j max_i Xij, Q = O-G, QR = Q/G; VP mean pairwise Euclidean distance and VG mean across-substrate sample clonal variance. Q is a descriptive, optimistic resource-specific sorting envelope under equal substrate weights; not a measured benefit, an ancestral compromise, observed mixture yield, or fitness R. Same clone counts across populations. Source competition measures are W_S and W_M (static and mixed assay) relative to ancestral reference. Delta = log W_S - log W_M, logavg = (log W_S + log W_M)/2. Equal weight on each founding population. Between-history two-sided exact permutation reference 924 allocations; within-history predictor association on centered values with 6!^2=518400 permutations, leave-one-founding-population-out history-only vs added common slope prediction, no technical replicates as independent. All post-source exploratory; no causal mediation or equivalence conclusion.

## Executed original-row results
| Metric | S evolution | M evolution | S-M | p |
|---|---:|---:|---:|---:|
| VP | 1.6006063 | 1.3454396 | .2551667 | .1558442 |
| Mean OD | .6093986 | .5898783 | .0195203 | .4307359 |
| G | .7395417 | .6675091 | .0720326 | .0649351 |
| O | .8202663 | .7552210 | .0650453 | .0974026 |
| Q | .0807246 | .0877120 | -.0069873 | .3939394 |
| QR | .1103043 | .1315796 | -.0212754 | .1255411 |
| QR all 96 | .1122056 | .1388304 | -.0266248 | .0584416 |
| W_S | 1.9035826 | 1.3285624 | .5750202 | .0108225 |
| W_M | 1.1664132 | 1.3555400 | -.1891269 | .3787879 |
| Delta | .4807016 | .0037801 | .4769215 | .0108225 |
| logavg | .3739899 | .2753144 | .0986755 | .3744589 |
| CFU/g | 1159000 | 3850000 | -2691000 | .0043290 |
| total CFU | 28975000 | 11550000 | 17425000 | .0086580 |

QR leave-one-population contrast range [-.02701435,-.01464003]; the point difference is stable to single omissions, but p=.126 does not establish a negative or zero effect. No formal equivalence test. Source competition means and environment interaction reproduce the published qualitative result, not a novel discovery of local adaptation. Density denominator reversal reflects the deliberately different soil mass and is prior published context.

| Outcome | Predictor | centered r | exact p | history-only RMSE | added RMSE |
|---|---|---:|---:|---:|---:|
| Delta | QR | -.01185578 | .97345486 | .28104279 | .34334716 |
| Delta | VP | -.29425335 | .38341628 | .28104279 | .31649619 |
| Delta | mean OD | .14641703 | .65949267 | .28104279 | .30279671 |
| logavg | QR | -.47830842 | .16788387 | .20029974 | .20259834 |
| log CFU/g | QR | -.07008977 | .79229167 | .54675819 | .58513137 |
| log CFU/g | VP | .46055227 | .08986304 | .54675819 | .50850460 |

Primary QR-to-Delta association leave-one-population range [-.41476,.27302], prediction error worsens by 22.17%. No support that sorting opportunity explains local performance reaction norms. The modest VP density prediction gain is exploratory, not confirmatory and not a mechanistic finding. No multiplicity-adjusted inference. Do not pool these effects with Padfield's mixture response: distinct endpoint and intervention.

## Biological synthesis and next gate
The experiment supports environment-dependent adaptation while additional benefit of choosing specialists over the best observed generalist remains unestablished. Its published specialist diversity finding need not imply a higher sorting envelope, because a common increase in G and O can leave Q unchanged. The data do not demonstrate shared ancestral conflict or specialization *causing* the fitness reaction norm. This complements (not replicates) Padfield's failure of the OD envelope to predict matched mixture yield. SCH defines causal conflict, BALANCE compares feasible alternative architectures, BITA tests ecological route and realized performance, SLK connects R-K, PAYOFF tests selective maintenance. Maintain separate empirical axes for phenotypic variation, potential sorting, group benefit and genotype-specific selection. Next independent source should have genotype-resolved mixtures and reciprocal invasion across the same resources, not a third unmatched productivity assay. No flagship/main changes.

## Reproducibility
Complete original-row calculations executed in JavaScript with connector-reported original blob IDs; the Python replay verifies actual downloaded raw bytes against those hashes and has numeric anchor assertions. Source is fixed to archived release. CI is tracked separately; this note does not assert its result.
