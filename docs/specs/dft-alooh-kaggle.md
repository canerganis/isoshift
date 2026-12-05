# DFT check of the AlOOH isotope double difference on Kaggle CPU (plan, awaiting Can's approval)

Status: plan only. Nothing has been computed or sent to Kaggle. Source: vault handoff `Handoff-2026-12-05-Kaggle-DFT.md`. Branch `post-hackathon`. The frozen F01 headline (decision 07) is not touched.

## Question

Is the harmonic ΔΔF_iso(δ-AlOOH minus diaspore) of the three MLIPs reproduced by DFT on the same PES family they were trained on? This isolates MLIP error only. DFT here is still GGA and harmonic: it says nothing about functional error or anharmonicity.

## Relation to existing decisions

* C-terra-v2, W5: the benchmark bounds the MLIP double-difference error at about 0.5 meV/H but has no O-H pair. This plan adds one O-H pair. It closes W5 only for AlOOH.
* Decisions 17 to 19 (P12 PIMD): pair 3 of P12 is the same pair (b = mp-23807, a = mp-625152, ddF_harm = +3.07 meV/H, MACE). PIMD measures the anharmonic correction on the MACE PES; this plan measures the error of the harmonic term itself. Orthogonal, no shared compute (PIMD is local GPU, paused since 24 Oct; this is Kaggle CPU).
* Identity check: mp-625152 is diaspore (16 atoms, experimental), mp-23807 is δ-AlOOH (8 atoms, Pmn2_1). Decision 18 item 3 calls mp-625152 "delta-AlOOH"; the card, P12 and `mp_h.json` say diaspore. The label in decision 18 is a typo; the ids are right.

## Phase 0 findings (zero compute, 5 Dec)

1. **The existing DFT reference is PBEsol, not PBE.** MDR `vasp-settings` for mp-23807: `GGA = PS`, ENCUT 520, 3x3x2 supercell, k 2x2x2. The 9 Nov QE pilot (`results/dft_pilot/`) also used `input_dft='pbesol'`. The MLIPs are trained on PBE(+U) data, so ML error is isolated only by PBE. Main runs use PBE; the MDR PBEsol δ-AlOOH force constants give a free functional-sensitivity point for one phase.
2. **δ-AlOOH is DFT-stable at 0 GPa; the "imag_dft" flag is a missing-NAC artefact.** `benchmark.py` line 63 loads MDR data with `is_nac=False`. With NAC off the minimum is -2.42 THz at q = (0, 1/7, 0), 0.06 to 0.09% of mesh modes. With MDR's own Born charges (`is_nac=True`) there is no imaginary mode on 11x7x6 or 20x14x12 meshes. W5 used `imag_dft` to rule out O-H pairs ("the three O-H pairs with large ΔΔF all have DFT imaginary modes"); the same artefact may apply there. Reported here, not acted on in this plan.
3. No usable DFT number for the pair exists in the repo: diaspore is in neither MDR nor the local MP phonon set, and the MP JSONs hold only band structure and DOS.

## Target quantity (same definition as the MLIP numbers)

Harmonic ΔΔF_iso = [F_D - F_H](δ) - [F_D - F_H](diaspore) at 300 K (also 0 and 600 K), fixed relaxed geometry at 0 GPa, D mass 2.01410 u, translations removed as in `isoshift/phonons.py`, reported in meV/atom and meV/H with an assert that meV/H = 4 x meV/atom for AlOOH. MLIP counterparts already in the repo: +0.52 / +0.77 / +0.83 meV/atom (MatterSim / MACE / ORB), i.e. about +2.1 to +3.3 meV/H.

Three settings, as in the existing benchmark:
* (a) DFT on the DFT-relaxed geometry,
* (b) each MLIP on the same DFT geometry, same supercell, same q-mesh (sampling error cancels),
* (c) each MLIP on its own relaxed geometry (the published numbers).

(a) vs (b) is the PES error; (b) vs (c) is the geometry error. A 15 GPa point (where the card's transition sits) is optional, decided after Phase 1 timing.

## Phases

**Phase 1, timing probe (needs approval).** One private Kaggle CPU notebook, about 1 h: QE 7.6 (conda-forge, as in `Projects/kaggle/qe-smoke`), PBE, SSSP-efficiency-type pseudopotentials. Diaspore primitive cell vc-relax at 0 GPa; one SCF of one supercell displacement; one DFPT irrep at Γ. Output: seconds per SCF iteration and per irrep on Kaggle hardware, peak memory. Also check Kaggle's current session and concurrency limits on kaggle.com/docs (the tool note says they are from memory). Decides finite displacements vs ph.x and gives a measured estimate.

**Phase 2, production (needs a second approval with the measured estimate).** Both phases relaxed in PBE; harmonic phonons; checkpointed in pieces under 12 h, outputs pulled after each session. Convergence shown on the target ΔΔF_iso itself: cutoff (two values), k mesh (two densities), phonon sampling (two supercell sizes or q grids), and NAC on/off for DFT. MLIP settings (b) and (c) computed with the existing CPU code (few minutes, new force calls, also covered by this approval).

**Phase 3, write-up.** `docs/findings/F14-dft-alooh.md` (next free number to be checked) with all three settings, convergence table, and limits. Whether it enters the paper is Can's call.

## Pre-registration (committed before any DFT number is seen)

* Sign test: DFT ΔΔF_iso(300 K, 0 GPa) has the MLIP sign (positive) and its value minus 2 u_conv is above zero.
* Size test: |ΔΔF_DFT - ΔΔF_MLIP(b)| per model against max(2 u_conv, 0.5 meV/H), where 0.5 meV/H is the W5 benchmark MAE. Reported per model, no pass/fail headline.
* u_conv = largest change of ΔΔF_iso across the convergence steps, added linearly.
* Any outcome is reported, including a sign reversal.

## Rough cost (not measured; Phase 1 replaces this)

The 9 Nov pilot ran a 96-atom PBEsol SCF in 16 to 20 min on 8 local processes. Kaggle has 2 physical cores at 2.2 GHz, so expect roughly 1 h per 96-atom displacement. Diaspore (Pnma, four 4c sites) and δ-AlOOH need on the order of 20 to 30 displacements together at one supercell size. With relaxations and one convergence doubling: about 40 to 60 Kaggle CPU hours, so 4 to 6 sequential 12 h sessions, fewer if Kaggle allows parallel CPU sessions. GPU quota is not used. Local machine is not used.

## Limits

PBE harmonic only. Proton disorder in δ-AlOOH, H-bond symmetrisation and anharmonicity are outside it. A match means "the MLIPs reproduce their training functional on this pair", not "the rule is validated by DFT".
