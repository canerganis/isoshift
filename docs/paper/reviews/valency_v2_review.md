# Valency Review of v2 (W_kqr3a38p), 10 Nov 2026

Read from the Hub on 25 Nov 2026 (Conversation tab, version 2). Reviewer read the Hub text of v2, not the PDF. Correctness 8/10, overall 5/10. Becomes publicly readable on the Hub in the week of 30 Nov 2026 (scores stay private). Replies cannot be attached to v1 or v2; answer in v3.

Summary: derivation and sign conditions internally consistent; slopes and counts agree across text and tables. Central limitation: no DFT double difference on representative stable O-H screen pairs, and a benchmark mean is called an error bound.

## Weaknesses and requested changes

W1 major. "bounds the double-difference error at about 0.5 meV per H" (Methods, Potentials and phonons). 0.49 is a mean; max 2.0 at DFT geometries, mean 0.68 and max 2.3 at model geometries. Change: report means and maxima, no bound.
W2 major. No DFT double difference on O-H screen pairs; Results sentence "A positive slope means ... is destabilised by deuteration" reads as physics. Change: DFT phonons on a prespecified, diverse set of dynamically stable O-H pairs (successes and exceptions), compare sign and slope with models and baseline; until then qualify as a prediction of the potentials.
W3 minor. Conclusion states sign rule with C < 1 only. Change: add that the stretch term must itself carry the sign of delta r.
W4 minor. Residual criterion is per atom, results per H (0.02 meV/atom per pair is up to 0.02 x atoms/H per H). Change: report residual per H at each scored temperature and the number of rows whose direct and projected signs differ.
W5 minor. "equivalent in sign" for O-H vs O...O (184 vs 183 of 211). Change: paired 2x2 table with disagreement rate; say "similar observed accuracy".
W6 minor. Table II row goethite to epsilon-FeOOH: the range -511 to -11 is all negative, so the stated reason is wrong. Change: say the 2600 to 3100 band gives a negative shift; assigning the stretch to the higher component could reverse it.
W7 minor. Cutoff example uses rho (O-H reduced-mass ratio) but 9.0 and 17.9 meV are for sqrt(mD/mH). Change: rho_mode, pure-H example with sqrt(mD/mH), contribution +-g_q kBT ln(rho_mode)/N_H with sign set by which phase keeps the mode.
W8 minor. "integrates |w| for imaginary modes" (Hub text turned omega into w; PDF has |omega|). Change: "The quadrature uses |omega| for imaginary modes."
W9 minor. Formula majority not defined (over evaluations or over pair majorities, ties). Change: define, report tied formulas.
W10 minor. Cell relaxation criterion: does the stop test include cell gradients or stress tolerance? Change: state optimizer, cell filter, scaling, stress tolerance or residual stresses.
W11 minor. Eq. 4 uses w_q, text and Eq. 5 use g_q. Change: w_q to g_q.
W12 minor. Gain from 185 to 210 of 212 between 300 and 600 K is 20 of 25 from mp-985293. Change: formula-level paired changes with clustered intervals, with and without mp-985293, against the baseline.

Strengths: conditional geometry to isotope link via projection decomposition; explicit tests of limits (baselines, weak-bond failure, threshold sensitivity, failed prospective test).
