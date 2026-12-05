# DFT check of the AlOOH isotope double difference on Kaggle CPU

Status: plan v2, reconciled between Claude (Opus 5.5) and Astra 6.2 (two rounds, xhigh; replies kept in the session scratchpad and summarised here). Can approved the timing probe on 5 Dec; it is running. **Production needs Can's separate approval of the measured forecast (section 5).** The scoring rule is pre-registered in `docs/predictions/P13_dft_alooh.md`, committed before any DFT value of X exists. The frozen F01 headline (decision 07) and the PIMD decisions 17 to 19 are not touched.

## 1. Question and limits

Does harmonic PBE reproduce the MLIP isotope double difference on the paper's testable pair?

X = (F_D − F_H)(δ-AlOOH, mp-23807) − (F_D − F_H)(diaspore, mp-625152), 300 K, 0 GPa, each phase at its own static minimum, meV/atom (meV/H = 4 × meV/atom). Positive X: deuteration favours diaspore relative to δ.

Frozen comparators (`results/decompose_pairs.csv` line 246, direct endpoint subtraction): **MACE +0.768549, ORB +0.833569, MatterSim +0.518600 meV/atom**.

What it can show: MLIP error against the PBE-family Hamiltonian it was trained on, for one O-H pair. What it cannot show: functional error, anharmonicity, proton disorder, the 10 to 20 GPa card shift, or the general F01 rule. It is not to be written as "DFT validates the rule".

Relation to other work:
* W5 (C-terra-v2): adds one stable O-H pair to a benchmark that has none. Closes W5 for AlOOH only.
* P12 PIMD pair 3 is the same pair. PIMD measures the anharmonic correction on the MACE PES; this measures the error of the harmonic term. Orthogonal; this DFT value does not replace P12's same-cell harmonic reference.
* The 10/15/20 GPa card value is a QHA Gibbs difference with isotope-specific volume minimisation (`card_alooh.py`); a single Hessian cannot reproduce it. A pressure check would need a separately approved volume scan.

## 2. Phase 0 findings (no compute)

1. **Existing DFT references are PBEsol.** MDR `vasp-settings` for mp-23807 has `GGA = PS`; the 9 Nov QE pilot used `input_dft='pbesol'` and the theoretical mp-625054, not diaspore, so its timing does not price this job.
2. **δ-AlOOH is DFT-stable at 0 GPa; the archived "imag_dft" is a missing-NAC artefact.** `benchmark.py:63` loads MDR with `is_nac=False`: minimum −2.417 THz at q = (0, 1/7, 0), eigenvector 3% H, 53% Al, 44% O. With MDR's own Born charges: 0 of 11,088 (11×7×6) and 0 of 80,640 (20×14×12) modes below −0.05 THz. Reproduced independently by Astra (phonopy 4.8.3).
3. **W5's hydroxide exclusions still stand.** With their own Born charges Ca(OH)2 mp-23879 (−3.38 THz), NaOH mp-23891 (−11.53) and RbOH mp-643043 (−9.98) stay unstable on doubled meshes (Astra). The NAC fix rescues only δ-AlOOH.
4. **Label typo in decision 18, item 3:** mp-625152 is diaspore (Pnma, 16 atoms), not δ-AlOOH. The ids used in P12 are right.
5. **Card mesh definition** (`decompose.py:61`): even, shifted, Γ-free mesh, each dimension `clip(2*round(40/L/2), 4, 12)`, modes kept only strictly above 0.1 THz, no NAC. δ 12×10×8 (all models); diaspore 12×8×4 (MACE), 12×10×4 (ORB, MatterSim), screen axis order. Diaspore MP axes (4.386, 9.387, 2.838 Å) differ from screen axes (2.838, 4.386, 9.387 Å): every grid below is in screen order and is mapped explicitly.
6. `phonopy_with_masses` (`isoshift/phonons.py:139`) drops NAC parameters when cloning masses; the DFT path must carry Born charges through H/D remassing explicitly.

## 3. Method

* **Hamiltonian:** QE 7.6 (conda-forge), PBE, fixed occupations, no U, no dispersion. PSlibrary 1.0.0 PAW: `H.pbe-kjpaw_psl.1.0.0`, `O.pbe-n-kjpaw_psl.1.0.0`, `Al.pbe-n-kjpaw_psl.1.0.0`, SHA-256 pinned in the probe report. Same H potential for both isotopes. Masses H 1.00782503, D 2.01410178, O 15.999, Al 26.9815385 u.
* **Geometry:** ordered MP structures, vc-relax at 0 GPa to max force ≤ 2×10⁻⁴ eV/Å and max stress component ≤ 0.02 GPa, re-relaxed at each electronic setting. Check after every relax: space group (31, 62), H donor identity, O-H, H···O, O···O, volume. A switched donor, centred proton or collapsed polymorph stops scoring.
* **Phonons:** primitive-cell DFPT (`ph.x` → `q2r.x` → phonopy) or finite displacements in the MLIP's own 96-atom cells (δ 3×2×2, diaspore 3×2×1, 0.01 Å, 16 + 16 displacements). The probe timings decide (section 5); on a cost tie, matched FD wins because it gives setting (b) identical periodic sampling.
* **NAC:** PBE Born charges and dielectric tensors for both phases. NAC-on is the physical reference and the stability gate; NAC-off with the same force constants is the like-for-like comparison with the MLIPs (which have no NAC) and is the scored X. X_on − X_off is reported.
* **Thermodynamics:** the repository's code and constants on the card meshes, plus doubled and tripled meshes; original q-weight normalisation; 0.1 THz cutoff sensitivity reported.

### Convergence (each row yields both phase shifts and X)

| Row | δ / diaspore grid (screen axes) | Setting |
|---|---|---|
| Coarse reference | 2×2×2 / 2×2×1 | 70/560 Ry, k spacing 0.25 Å⁻¹ |
| Cutoff control | same | 60/480 Ry, 0.25 Å⁻¹ |
| k control | same | 70/560 Ry, 0.32 Å⁻¹ |
| Production range | 3×3×3 / 3×3×2 | 70/560 Ry, 0.25 Å⁻¹ |
| Solver/geometry control | complete 2×1×1 pair | force/stress limits halved, SCF and response thresholds ×0.1 |
| FD only | complete pair | 0.005 vs 0.01 Å |

DFPT q counts on the relaxed cells: about 12 irreducible q (coarse pair) and 16 (production pair), about 50 phase–q calculations in total with shared Γ. 4×4×4 / 4×4×2 is held in reserve for a range step that does not settle, if it fits the cap.

**U** (numerical allowance) = sum of absolute changes in X from the last cutoff step, the k step, the coarse-to-production range step, integration (largest change across card, doubled and tripled meshes, and the 0.1 THz cutoff) and the solver/geometry control, plus displacement amplitude for FD. Acceptance grade U ≤ 0.10 meV/atom; 0.05 grade only if cutoff and k checks are also repeated at production range and still sum to ≤ 0.05. Missing controls, unresolved oscillation or U > 0.10 leave X unscored and reported as such.

### MLIP side (CPU, small)

For each model: reproduce its frozen value first; then FD phonons at its own geometry and at the PBE geometry with the same range and integration mesh as the DFT comparison; record residual MLIP forces at the PBE geometry. This splits each residual into sampling, geometry and curvature parts. It explains the score; it does not change it.

## 4. Kaggle execution

Private notebooks, one writer. At most 10 h of scheduled work per 12 h session; long q points split with `start_irr`/`last_irr`; QE stopped cleanly before the deadline. Each run's `/kaggle/working` (≤ 20 GB, kept by Kaggle) is mounted as input to the next: input and UPF hashes, geometries, q/irrep manifest, finished dynamical blocks, logs, restart bundle, checksums verified on restore. Cross-session restore is demonstrated in the first production notebook before relying on it. Local machine: no DFT; MLIP CPU work with at most 4 workers. GPU quota is not used.

## 5. Cost forecast (input to Can's production decision)

Budget proposal: 60 Kaggle notebook-hours, cap 80 including the probe. From the probe: per-irrep DFPT time summed over the real irrep lists, or per-displacement FD time (a δ displacement and larger-range FD cells still need timing), plus relaxations, Born charges, setup and checkpoints, plus 25% contingency on response work. If the probe and fixed overhead take about 16 h, about 35 h of response work fits the target and 51 h the cap.

After the probe the conductor brings Can: the measured forecast for both routes, the recommended route (cheaper complete route that fits 80 h, 30 GB RAM and 20 GB output; matched FD on a tie), and the number of sessions. Production starts only on Can's go. If neither route fits, the forecast and the options are reported instead. Skipped or timed-out probe steps count as missing measurements.

## Amendment 1 (6 Dec 2026): option B, staged

**Withdrawn on 6 Dec 2026, not executed.** After decision 20 Can stopped the check at the probe (option C). Kept as a record of the plan; the addendum P13a was never committed or used.

The probe forecast (`dft-alooh-forecast.md`) puts the plan above at about 280 to 340 notebook-hours, over the 80 h cap. Can chose option B, the matched-range DFPT, staged with a cost stop at 95 h. It is scored by the separate addendum `docs/predictions/P13a_dft_alooh_matched.md`. P13 stays unscored until a range row exists.

* Main setting: 70/560 Ry, k 0.32 Å⁻¹. DFPT q grids: δ 3×2×2 and diaspore 2×1×3 in MP axes. Born charges and dielectric tensor come from the Γ calculation (`epsil=.true.`).
* **Stage 1:** two private notebooks in parallel, one per phase. Each lane runs a vc-relax from the probe geometry, with a retry from the last geometry if BFGS stops, and then an SCF. It then lists its q points (`only_init`, `lqdir=.true.`) and runs DFPT one q at a time in an order that puts an interior q early. The lane stops cleanly before the 12 h limit and saves a checksummed checkpoint. Later sessions mount it and continue with `recover=.true.`.
* **Decision point after the first session of both lanes:** recompute the forecast from the measured interior-q timings and apply the 95 h stop rule.
* **Stage 2:** finish the remaining q points, then run the Γ-only control pairs (k 0.25, 60/480, tight solver, each with its own relax), integrate, and score P13a.

## 6. Output

`docs/findings/F14-dft-alooh.md` (number to be checked when written): X with U and grade, both phase shifts, NAC-on value, the P13 verdicts per model, the MLIP split, every convergence row, every failed or incomplete run. Results under `results/dft_alooh/`. Whether it enters the paper is Can's call.
