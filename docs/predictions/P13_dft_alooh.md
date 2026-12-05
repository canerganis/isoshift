# P13. DFT (PBE, harmonic) check of the AlOOH isotope double difference: pre-registered scoring rule

Committed before any DFT value of X exists. Plan: `docs/specs/dft-alooh-kaggle.md` (v2). The timing probe running at commit time computes relaxations and response timings only, no free energy.

**Quantity.** X = (F_D − F_H)(δ-AlOOH, mp-23807) − (F_D − F_H)(diaspore, mp-625152) at 300 K, 0 GPa, each phase at its own static PBE minimum, in meV/atom, NAC off (like-for-like with the MLIPs), card integration rule (spec section 2, item 5). U is the numerical allowance defined in spec section 3.

**Predictions (frozen, `results/decompose_pairs.csv` line 246):** m = +0.768549 (MACE), +0.833569 (ORB), +0.518600 (MatterSim) meV/atom.

**Gates before scoring.** NAC-on PBE has no confirmed non-translational mode below −0.05 THz in either phase and either isotope; geometry checks pass (space groups 31 and 62, H donors unchanged, no centred proton); U ≤ 0.10 meV/atom with all convergence rows present. A failed gate means "not scored", reported with the values.

**Direction.** Supported if X − U > 0. Contradicted if X + U < 0. Unresolved otherwise.

**Magnitude, per model.** Agreement if |X − m| + U ≤ 0.15. Disagreement if |X − m| > 0.15 + U. Unresolved otherwise.

**Reported whatever the outcome:** X, U and its grade (0.10 or 0.05), both phase shifts, X_on − X_off, all three signed residuals X − m, the MLIP geometry/curvature split, every convergence row, every failed or incomplete run. A contradicted direction is reported as a failed prediction, not reworded.

**What a result means.** Agreement: the MLIPs reproduce harmonic PBE on this pair. Disagreement: a measured pair-specific MLIP error, partly explained by the common-geometry rows. Neither says anything about functional accuracy, anharmonicity, proton disorder, the pressure card or the general F01 rule.
