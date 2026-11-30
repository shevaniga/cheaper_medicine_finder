# Phase 5 – Validation Report

## 1. Matched-Pair Validation

A sample of 100 matched medicine pairs was manually reviewed.

| Review label | Count |
|---|---:|
| Correct | 89 |
| Wrong | 5 |
| Unsure | 6 |
| Pending | 0 |
| Total | 100 |

**Baseline matching precision: 94.68%**

Precision was calculated using decided labels:

Precision = 89 / (89 + 5) × 100 = 94.68%

## 2. Unmatched-Record Validation

A sample of 50 unmatched medicine records was reviewed.

| Review label | Count |
|---|---:|
| No match found | 38 |
| Unsure | 10 |
| Potential missed match | 2 |
| Pending | 0 |
| Total | 50 |

## 3. Incorrect Matching Analysis

Five incorrect matched pairs were identified.

| Error category | Affected pairs |
|---|---:|
| Missing ingredients | 2 |
| Missing release formulation | 3 |
| Total | 5 |

### Identified problems

1. Cycloprox and Spaspokran: Third ingredient missing from parsed composition.
2. Nefidinol Retard and Marknif: Release formulation mismatch.
3. Lithosun SR and LC: Release formulation mismatch.
4. Aceclomac Plus and Accetiz P: Third ingredient missing from parsed composition.
5. Indep Plus and Libotryp XL: Extended-release formulation mismatch.

## 4. Potential Missed Matches

Two unmatched records were flagged for further investigation:

- Kymolol 25 Tablet ER
- Cisade Mps 10 mg/125 mg Tablet

These require additional composition and formulation verification.

## 5. Conclusion

The initial matching validation achieved 94.68% precision on decided labels.

The main sources of incorrect matches were incomplete ingredient extraction and missing release-formulation information.

Further improvements to these areas are required before finalizing the matching system.