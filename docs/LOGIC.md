# Apothecary Core - Logic & Models

## Pharmacokinetics
We use a 1-compartment model for drug concentration decay:
`C(t) = C0 * e^(-kt)`
where `k = ln(2) / half_life`.

## Risk Scoring
Overall risk is calculated as the maximum of pairwise interaction scores.
Pairwise scores are either retrieved from the database (deterministic) or calculated based on shared primary organ systems (probabilistic).

## Clinical Reasoning
Confidence scores for substance suggestions are calculated based on the weighted sum of symptom-relevance scores normalized by the number of input symptoms.
