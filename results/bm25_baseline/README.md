# CompliRAG - BM25 Baseline

## Objective

Evaluate company-specific lexical retrieval
for compliance rule identification.

## Dataset

- 210 synthetic compliance rules
- 6 companies
- 30 pilot conversations
- 265 annotation records
- 47 human review records
- 256 known relevant conversation-rule pairs
- 39 known violated conversation-rule pairs

## Retrieval Configuration

- Algorithm: BM25Okapi
- k1: 1.5
- b: 0.75
- epsilon: 0.25
- Company-specific indexes
- Full-conversation queries
- Hebrew text normalization
- Whitespace tokenization
- Evaluation depths: 1, 3, 5, 10, 15
- No mandatory rule augmentation
- No semantic retrieval

## Main Results at K=15

| Metric | Result |
|---|---:|
| Macro Recall | 71.35% |
| Micro Recall | 70.70% |
| Macro Violation Recall | 79.05% |
| Micro Violation Recall | 74.36% |
| MRR | 0.9667 |
| Hit Rate | 100.00% |
| Observed Judged Precision | 95.80% |
| Annotation Coverage | 41.56% |
| Unjudged Rate | 58.44% |

## Error Analysis

- Retrieved relevant pairs: 181/256
- Retrieved violation pairs: 29/39
- Missed relevant pairs: 75
- Missed violation pairs: 10
- Missed mandatory relevant pairs: 70
- Missed mandatory violation pairs: 8

Mandatory rules account for 93.33% of missed
known relevant pairs.

The findings motivate mandatory rule augmentation
and semantic retrieval experiments.

## Directory Structure

- tables/: Aggregated evaluation metrics
- figures/: Performance visualizations
- retrieval/: Detailed rankings and ground truth
- error_analysis/: Retrieval failure analysis
- metadata/: Experiment configuration and manifest

## Limitations

The evaluation uses synthetic pilot conversations
and partially validated annotations.

Relevance judgments are non-exhaustive.

Observed judged precision is not definitive
retrieval precision.

The results are exploratory and should not be
generalized without further evaluation.

## Reproducibility

See metadata/experiment_config.json for the
dataset revision and software versions.

The original BM25 baseline remains unchanged
for future retrieval comparisons.
