# Methods and interpretation

## Study scope

The source comprises two released analytic samples, with 276 and 256 participants. Both are simulations with randomized instruction conditions. The assignment contrast is restricting minus affording throughout the extension. Table 3 explicitly follows the original affording-minus-restricting direction. The available sample is conditional on the original release’s screening. Within-release screening checks are sensitivity analyses.

## Reproduction and secondary analyses

1. Validate both SPSS inputs using file hashes. Verify study and arm counts, scores, and item-level response polarity against the original article and source release.
2. Reproduce the original manipulation checks, H1–H2 negative-binomial paths, and H3 Gaussian path model. The H3 fit includes correlated endpoint residuals and reproduces the reported rounded global fit. Seeded Python bootstrap intervals use separately generated draws.
3. Estimate Study 2 actor-by-threshold differences with simultaneous intervals. Compare separate actor ratings against the published maximum summary and quantify within-person attribution patterns.
4. Standardize behavioral models to an expected count out of four. Estimate fixed-item and between-study contrasts, with an explicit sensitivity to the checkout-fee dilemma.
5. Compare recommendation-following on four dilemmas with the six common distractors and probe the effect of excluding two near-ceiling comparator items.
6. Estimate indirect associations using study-specific proportional-odds mediator distributions and three outcome families. Integrate predictions over the mediator’s observed support. Keep the linear residual-correlation and measurement sensitivity analyses separate from the ordinal-distribution estimate.

The notebook records the full estimands, assumptions, and interval methods. It uses 4,999 draws for empirical contrasts and 1,999 draws for model-based intervals, with seed 16026.

## Interpretation for the manuscript

- **Behavior:** The effect is consistent across the modeled specifications within the screened samples. Direct between-study intervals quantify uncertainty in cross-study similarities.
- **Responsibility:** Study 2 supports an effect on reported post-task perceptions. The independently rated actors can each receive high responsibility. The actor-specific evidence informs perceived accountability in the simulation. Theoretical responsibility allocation remains a separate normative question.
- **Mediation:** The release supports an assumption-sensitive indirect association. Early self-responsibility was measured after assignment, and the two studies use different definitions. The analysis is outcome-aware secondary research.
- **Journal materials:** Use the journal’s current instructions for anonymization and manuscript figure captions. The source archive includes numbered EPS artwork and a data provenance statement. AI-assisted code development is documented in [NOTICE.md](../NOTICE.md).

[Original publication](https://doi.org/10.1007/s10551-025-06034-5) · [Journal submission instructions](https://link.springer.com/journal/10551/submission-guidelines)
