# AlOOH DFT check: measured forecast after the timing probe (5 Dec 2026)

Input to Can's production decision (spec `dft-alooh-kaggle.md` section 5). Raw probe output: `results/dft_alooh/probe/`. No free energy and no X has been computed. Forecast checked by the advisor reviewer before it went to Can.

## Probe result

Kaggle kernel `isoshift-alooh-dft-probe`, finished in 6.82 h. QE 7.6 and OpenMPI 5.0.11 from conda-forge, PBE PSL 1.0.0 PAW. **All probe settings were 60/480 Ry and k spacing 0.25 Å⁻¹**; the plan's main setting is 70/560, so every timing below is scaled by (70/60)^1.5 ≈ 1.26 where it applies.

| Item | Measured |
|---|---|
| MPI ranks | 2 ranks 19.1 s per SCF iteration, 4 ranks 19.4 s. The machine is 2 physical cores; hyperthreads give nothing. |
| δ vc-relax | 21 min. BFGS stopped on a history reset. Max force component 4.5×10⁻⁴ eV/Å, above the 2×10⁻⁴ limit. Stress components ≤ 0.01 kbar. **Not accepted**; it needs a re-relax. |
| Diaspore vc-relax | 1.72 h. BFGS converged, final P = −0.22 kbar, marginally over the 0.2 kbar target. |
| Geometry checks (spglib, nearest-O donor) | δ: Pmn2_1 (31), V −0.19% from MP, donors unchanged, O-H 1.039 Å, H···O 1.513 Å, O···O 2.551 Å. Diaspore: Pnma (62), **V +3.65% from MP** (the MP cell started at 77.9 kbar under this PBE setup), donors unchanged, O-H 1.014 Å, H···O 1.637 Å, O···O 2.562 Å. The asymmetric volume change matters for the planned MLIP geometry split. Its cause (for example the functional behind each MP structure) is not checked. |
| DFPT, δ (24 modes) | Γ: 80 k, about 170 s per 1D irrep, about 1.2 h per q. X: 160 k, about 380 s per 2D irrep, about 1.3 h per q. |
| DFPT, diaspore (48 modes) | Γ: 40 k, about 505 s per 1D irrep, about 6.7 h per q. X: 80 k, about 630 s per 2D irrep, about 4.2 h per q. |
| FD, diaspore 96 atoms (2×1×3 MP axes) | 2.74 h for one SCF from scratch (31 iterations), 7.4 GB RAM. |
| q and irrep lists | The ph.x `only_init` step failed (it needs `lqdir=.true.`). Irreducible q counted locally with spglib on the relaxed cells: coarse 8 + 4, production 8 + 8, matching Astra's 12 and 16. |
| Concurrency | A second private CPU notebook ran while the probe was running (22:42 to 22:45 local). At least 2 sessions can run at once; the upper limit was not tested. |

Cost model for one q: modes × measured seconds per mode at X × k-count factor relative to X. The factor is 1 for zone-boundary points, about 1.5 for on-axis 1/3 points, about 2 for in-plane points, and 3 to 4 for general points. Interior-q timings are not measured, so these factors carry about ±40%. k spacing 0.32 instead of 0.25 scales δ by 0.54 and diaspore by 0.65 (k-point counts).

## Plan v2 as written does not fit the 80 h cap

| Route | Total notebook-hours with probe, overhead and 25% contingency |
|---|---|
| DFPT, full ladder (coarse, cutoff, k, production, solver rows) | **about 280 to 340 h** |
| DFPT without the production-range row | about 140 h |
| FD in the MLIP cells | over 80 h at one setting before any control (32 displacements × 1.9 to 4.3 h at 70/560). The 288 and 384 atom range cells do not fit 30 GB RAM. |

The probe was also not clean (δ relax not accepted, q-list step failed). Under Can's conditional approval (start only if the probe is clean and the forecast fits 80 h), notebook 1 was **not** started.

## Options

**A. Raise the cap and run plan v2 unchanged.** About 280 to 340 notebook-hours. Kaggle CPU has no documented weekly quota, so the cost is calendar time and orchestration: about 6 to 7 days with 2 sessions in parallel, if every session is relaunched back to back (this conductor session kept open, or a relauncher Can approves). Gives the range-converged PBE X that P13 scores.

**B. Matched-range DFPT, as a separate pre-registered quantity (recommended).** DFPT on the q grids commensurate with the MLIP's own 96-atom cells: δ 3×2×2 (8 q), diaspore 2×1×3 in MP axes (4 q). q2r gives force constants with the same periodic sampling the frozen MLIP values used; they are integrated on the card meshes. Identical sampling does not mean identical truncation error: the two Hamiltonians can decay differently. Main setting 70/560 Ry, k 0.32 Å⁻¹. Electronic controls (k 0.25, cutoff 60/480, tight solver) as Γ-only pairs.
* Hours: about 32 h response at the main setting and 22 h controls; with 25% contingency 67 h, plus about 7 h relaxes, SCFs and Born charges, plus the 6.8 h probe: **about 80 h central, 70 to 95 h with the interior-q uncertainty**. It may cross the cap. About 3 days with 2 parallel sessions, same relaunch condition as A.
* Scoring: P13 stays as written. Its primary score stays "not scored" until a range row exists. A P13 addendum, committed before any DFT value, pre-registers the matched-range quantity X_m with its own rule. The addendum states that Γ-only electronic controls are a weaker proxy than the pre-registered coarse-pair controls.
* What it measures: the MLIP curvature error at matched sampling. What it does not give: a range-converged PBE X.
* Option A's production rows can be added later on top of B. The δ Γ and boundary points of B are reusable there; most diaspore points are not.

**C. Stop here.** Report the probe and the NAC finding (δ-AlOOH is DFT-stable at 0 GPa with NAC, spec section 2) and leave the double difference open.

## Notebook 1 changes needed before any build (either A or B)

* Re-relax δ with a tighter SCF threshold or a retry from the last geometry. The probe's settings gave the BFGS history reset.
* Record max force and max stress components in the report, so the gate needs no hand parsing.
* For B: main k spacing 0.32, and the diaspore interior q at (0, 0, 1/3) in MP axes. (1/3, 0, 0) is not on the 2×1×3 grid.
* Fix the q-list step with `lqdir=.true.`.

**Outcome, 6 Dec 2026:** Can stopped the DFT check here (option C) after decision 20 (`docs/decisions/20-journal-readiness.md`). Only the probe ran.
