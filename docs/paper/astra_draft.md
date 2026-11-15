# A short-bond rule for the isotope effect on polymorph stability in hydrogen-bonded crystals

Muhammet Can Erganiş  
Department of Metallurgical and Materials Engineering, Middle East Technical University, Ankara, Türkiye  
ORCID: 0009-0001-1397-6366

## Abstract

Hydrogen isotope substitution changes vibrational free energies and can alter polymorph stability. We examine whether mean covalent bond length predicts the direction of this effect in hydrogen-bonded crystals. Harmonic calculations with MACE, ORB and MatterSim yield 521 usable model evaluations across 220 polymorph pairs. The isotope free-energy double difference increases with mean X-H bond-length difference, with slopes of 0.11 to 0.13 meV per H per mÅ. In an O-H subset defined by a post hoc 0.99 Å regime boundary and a minimum bond-length difference of 5 mÅ, the short-bond sign rule succeeds in 185 of 212 evaluations, compared with 131 for a constant-sign baseline. Model majorities agree with the rule for 74 pairs and disagree for 10, all involving Al(OH)$_3$ structure mp-985293. Mode decomposition attributes these exceptions to bend and libration contributions that outweigh the stretch term. The rule fails for weak hydrogen bonds, and a prospective computational test fails its predefined acceptance criteria. Experimental comparisons provide partial consistency but no direct validation. An exploratory AlOOH calculation predicts a positive transition-pressure isotope shift. The result is a regime-limited computational correlation with explicit failure cases and experimental tests.

## Introduction

Replacing hydrogen with deuterium changes nuclear motion while leaving the Born-Oppenheimer potential-energy surface unchanged at fixed geometry. The resulting vibrational free-energy change can alter the relative stability of crystal structures. This matters when deuterated samples are used in neutron diffraction or when isotope substitution accompanies synthesis. A deuterated material need not have the same phase behaviour as its hydrogenous counterpart. In $\delta$-AlOOH, for example, the measured proton-disorder transition occurs at 9.0 GPa for AlOOH and 13.4 GPa for AlOOD (Sano-Furukawa et al., 2018). This transition is distinct from the diaspore to $\delta$-AlOOH boundary considered below.

The physical ingredients of hydrogen isotope effects are established. Isotope fractionation reflects differences in quantum nuclear free energy (Bigeleisen and Mayer, 1947). In hydrogen bonds, stretching and transverse motions can contribute with opposite signs. Stronger hydrogen bonding softens the covalent O-H stretch but can stiffen bending and librational motions. Their competition controls isotope preferences in molecular and biological environments (McKenzie et al., 2014, 2015). Mineral fractionation calculations also connect hydrogen bonding to D/H partitioning (Méheut et al., 2010). Isotope-dependent polymorphism is documented in individual molecular crystals, including a system in which deuteration favours the form with weaker hydrogen bonding (Ip et al., 2012).

These precedents motivate a quantitative question: across polymorphs of the same composition, does a simple structural descriptor predict the sign and approximate scale of the isotope contribution to relative stability? Large-scale harmonic isotope calculations for metal hydrides address gas-solid formation thermodynamics, where gas-phase contributions remain important (Bourgeois et al., 2018). Mass-differentiable path-integral methods address isotope free energies beyond the harmonic approximation, with reported applications to water and an oxalic acid crystal (Du et al., 2026). Neither comparison directly supplies a bond-length rule for a chemically varied set of solid-solid polymorph pairs.

The repository’s documented literature rechecks did not identify a comparable quantitative polymorph survey. That assessment is bounded by the searches recorded there, including substantial reliance on abstracts and search summaries. The contribution claimed here is therefore the calculated relationship, its quantitative slope, and its observed limits.

We evaluate the isotope double difference rather than the absolute polymorph free-energy gap. The static energy gap cancels from this quantity at fixed geometry. We then test whether deuteration favours the polymorph with the shorter covalent O-H bonds, distinguish the stretch contribution from transverse motion, and assess the result against spectroscopy, isotope measurements and a prospective computational test.

## Methods

### Isotope double difference

For polymorph $p$ and isotope composition $X$, the fixed-geometry harmonic free energy is

$F_X^p(T)=E_{\mathrm{static}}^p+F_{\mathrm{vib},X}^p(T)$,

with

$F_{\mathrm{vib},X}^p(T)=\sum_{\mathbf q j}w_{\mathbf q}\left[\frac{\hbar\omega_{\mathbf q j,X}^p}{2}+k_{\mathrm B}T\ln\left(1-e^{-\hbar\omega_{\mathbf q j,X}^p/(k_{\mathrm B}T)}\right)\right]$.

The wave-vector weights sum to unity. Quantities are normalized to equal stoichiometric amounts before differences are taken, and reported per atom or per H as stated.

We define

$\Delta\Delta F_{\mathrm{iso}}=[F_{\mathrm D}^b-F_{\mathrm H}^b]-[F_{\mathrm D}^a-F_{\mathrm H}^a]$.

A positive value means that deuteration destabilizes $b$ relative to $a$. Because $E_{\mathrm{static}}^p$ is identical for the isotopes at a given geometry, it cancels within each isotope difference. Consequently, the static gap between polymorphs does not enter this harmonic observable.

This cancellation does not eliminate errors in force constants, geometry or anharmonic physics. It also does not make an absolute transition pressure independent of the static energy surface. For pressure-dependent calculations, each isotope requires its own quasi-harmonic minimization,

$G_X^p(T,P)=\min_V\left[E^p(V)+F_{\mathrm{vib},X}^p(V,T)+PV\right]$.

The harmonic screen and the quasi-harmonic pressure predictions are therefore reported separately.

### Structures, pair construction and models

Structures were drawn from Materials Project and JARVIS-DFT. The construction retained hydrogen-containing, carbon-free compositions, matched reduced elemental formulas, and removed structural duplicates using primitive-cell reduction and structure matching. Source-energy prefilters retained gaps no larger than 25 meV per atom and primitive cells containing at most 32 atoms. Energies from different databases were never subtracted from one another.

The resulting input set contained 836 structures in 965 pairs. These are construction counts, not the population supporting the bond-length fit. After the computational and decomposition selections, the quantitative covalent X-H analysis contained 521 model evaluations across 220 distinct pairs and 63 formulas. A model evaluation denotes a particular pair calculated with a particular potential.

Quantitative results use MACE, ORB and MatterSim. Their recorded checkpoints are `medium-mpa-0`, `orb_v3_conservative_inf_mpa`, and `MatterSim-v1.0.0-5M.pth`, respectively. SevenNet, checkpoint `7net-mf-ompa` with modal setting `mpa`, contributes only to a separately reported sign-vote analysis. It was excluded from quantitative claims after the repository’s validation gate identified a 15.3% error in its LiH transverse-optical H frequency.

The models share PBE-level training information. Agreement among them measures consistency across related models, not independent validation against physical reality.

### Phonons and numerical qualification

Force constants were generated by finite displacements and reused for isotope substitution. The dynamical matrix was rebuilt as $D_X=M_X^{-1/2}\Phi M_X^{-1/2}$ and diagonalized with the isotope masses. The decomposition uses $m_{\mathrm H}=1.00782503$ u and $m_{\mathrm D}=2.01410178$ u.

The screen requested cell relaxation to a force threshold of $10^{-4}$ eV Å$^{-1}$ with a limit of 500 steps. Non-convergence was flagged rather than automatically excluded. The force-constant implementation uses a default displacement of 0.01 Å. Supercells targeted a minimum length of 9.5 Å subject to atom limits. Cached force constants were subsequently evaluated on shifted meshes without $\Gamma$ to reduce finite-mesh acoustic contributions.

Imaginary modes require particular caution. The accepted harmonic formulas assume mechanically meaningful branches, whereas production analyses used explicit numerical treatments of unstable and soft modes. The decomposition integrates absolute frequencies; its direct comparison route omits modes below the implemented frequency threshold. Their agreement is a numerical qualification, not a demonstration that unstable modes have valid harmonic thermodynamics.

In the frozen analysis, “clean” means that the mass-integral result and the direct isotope free-energy difference agree within 0.01 meV per atom for each structure. It does not certify relaxation convergence, dynamical stability or insensitivity to imaginary-mode treatment. Of the 212 headline evaluations, 42 retain a stored classical-limit warning, including all 28 involving the principal Al(OH)$_3$ exception. These flags were retained as diagnostics rather than used to improve the reported sign count.

### Structural descriptor and sign rule

For each H atom, the nearest non-H neighbour defines the covalent bond direction and length. The covalent subset requires these distances to be below 1.3 Å. Mean bond lengths are computed from the model geometries. The O-H-bearing subset is identified through the repository’s O-H donor analysis.

For a pair, define

$x=\bar r_b-\bar r_a,\qquad r_{\max}=\max(\bar r_a,\bar r_b)$.

The short-bond rule predicts

$\operatorname{sign}(\Delta\Delta F_{\mathrm{iso}})=\operatorname{sign}(x)$.

Thus, the phase with shorter covalent O-H bonds is predicted to gain relative stability upon deuteration. Shorter covalent O-H bonds generally correspond here to weaker hydrogen bonding; covalent bond length and donor-acceptor separation must not be conflated.

The frozen headline population uses $r_{\max}\geq0.99$ Å and $|x|\geq5$ mÅ, without a cut on the target free-energy magnitude. The regime boundary was chosen after inspecting the data. It is a model-derived operational boundary, not an independently established physical constant.

### Baseline and cross-validation

The constant-sign baseline predicts the majority sign of the isotope double difference in the training formulas. For the frozen headline comparison, each formula is held out while the baseline is determined from the remaining strong-regime O-H rows.

A separate nested threshold analysis reselects the boundary within each training fold. Candidate boundaries run from 0.97 to 1.03 Å in increments of 0.01 Å. Selection maximizes correct minus incorrect training predictions on the strong side, with the lower threshold selected in a tie. The chosen boundary and training-set baseline are then applied to the held-out formula.

This procedure addresses threshold-value selection within the specified analysis. It does not independently validate the earlier choice of descriptor, threshold grid or eligibility cuts. Rows also share structures and models, so pooled counts are not counts of independent experiments. Unique-pair majority outcomes are reported alongside model-evaluation counts.

### Mode decomposition

The isotope free-energy change can be written as a mass integral,

$F_{\mathrm D}-F_{\mathrm H}=-\int_{\ln m_{\mathrm H}}^{\ln m_{\mathrm D}}\langle K_{\mathrm H}(m)\rangle\,d\ln m$,

where

$\langle K_{\mathrm H}\rangle=\sum_{\mathbf q j}w_{\mathbf q}w_{\mathbf q j}^{\mathrm H}\frac{E_{\mathbf q j}}{4}\coth\left(\frac{E_{\mathbf q j}}{2k_{\mathrm B}T}\right)$

and $E_{\mathbf q j}=\hbar\omega_{\mathbf q j}$.

Projection of each mass-weighted eigenvector onto the local X-H direction gives the stretch weight,

$w_{\mathbf q j}^{\mathrm{str}}=\sum_{i\in\mathrm H}|\hat{\mathbf b}_i\cdot\mathbf e_{i,\mathbf q j}|^2$.

The complementary H displacement weight defines the perpendicular contribution. We refer to this operational component as bend and libration, while recognizing that crystal modes can mix local and collective motion. The production decomposition uses six-point Gauss-Legendre integration in logarithmic mass.

The pair contributions satisfy

$\Delta\Delta F_{\mathrm{iso}}=\Delta\Delta F_{\mathrm{str}}+\Delta\Delta F_{\perp}$.

For resolved stretch contributions, compensation is described by $C=-\Delta\Delta F_{\perp}/\Delta\Delta F_{\mathrm{str}}$. This ratio can become ill-conditioned near a vanishing stretch term.

### Predictions, comparisons and AI-agent workflow

Experimental comparison predictions were generally committed before the corresponding measurements were collected or opened. Literature agents collecting blind-test data were not shown model predictions. The prospective computational test fixed signs, eligibility and scoring before its phonon jobs began.

The chronology has explicit exceptions and qualifications. For the mineral fractionation comparison, predictions preceded data access, but the scoring rule was committed together with the result. For the temperature study, total free energies at the tested temperatures already existed before the later decomposition hypotheses were committed. The temperature re-scoring is therefore retrospective, even though the additional decomposition tests had recorded criteria.

The repository records a human-directed AI workflow. The author selected the research question and approved consequential decisions. A conductor agent coordinated calculations and analysis; literature agents retrieved sources; separate model sessions checked mathematical derivations; and councils reviewed claims and retained dissent. The submission-stage Valency Bond log contains 182 queries. Source extraction was checked because agent summaries alone were unreliable. The independent implementation described below used cached force constants but withheld the reference decomposition until its own calculations had been written.

## Results

### Bond-length correlation and sign performance

At 300 K, the isotope double difference increases with the difference in mean X-H bond length. Across the full clean covalent population, fitted slopes are 0.112, 0.117 and 0.128 meV per H per mÅ for MACE, ORB and MatterSim. The corresponding correlation coefficients are 0.76, 0.83 and 0.84. These are associations across polymorph pairs, not derivatives obtained by stretching a single structure.

The O-H strong-regime slopes differ from the screen-wide values because they describe a different population:

| Model | Screen-wide total slope | Strong-regime total slope | Strong-regime stretch slope | Strong-regime bend/libration slope | Headline signs correct |
|---|---:|---:|---:|---:|---:|
| MACE | 0.112 | 0.132 | 0.277 | −0.145 | 52/68 |
| ORB | 0.117 | 0.136 | 0.308 | −0.171 | 64/73 |
| MatterSim | 0.128 | 0.147 | 0.293 | −0.146 | 69/71 |

All slopes are in meV per H per mÅ. Bend and libration cancel approximately 50 to 56% of the stretch slope in the strong-regime fits.

The frozen sign rule succeeds in 185 of 212 evaluations across 84 pairs and 28 formulas, compared with 131 of 212 for the training-fold constant-sign baseline. By unique-pair model majority, 74 pairs agree with the rule, none tie, and 10 disagree.

Nested threshold selection gives 183 correct predictions among 210 held-out evaluations, compared with 131 for the baseline. It selects 1.00 Å in 30 of 31 folds. The fold holding out Al(OH)$_3$ selects 0.99 Å and scores 8 of 28, compared with 19 of 28 for the baseline. Thus, threshold selection depends strongly on whether the exceptional Al(OH)$_3$ structure is represented in training. The analysis does not establish a universal sharp boundary.

SevenNet agrees with the rule in its 10 eligible evaluations, compared with 7 for its baseline. Adding these sign votes gives 195 correct evaluations out of 222 against a baseline of 138, with 75 pair majorities correct and the same 10 incorrect. These supplementary votes do not enter the slopes or replace the principal model set.

### Al(OH)$_3$ exception and weak-bond failure

All 10 incorrect pair majorities contain Al(OH)$_3$ structure mp-985293. Materials Project lists this structure as experimental, and it has no imaginary modes in any of the quantitative models. Its mean model O-H lengths lie between 0.996 and 0.999 Å, just above the selected boundary, while its mean O···O contacts lie between 2.77 and 2.82 Å.

The stretch contribution retains the rule’s sign. The exception occurs because bend and libration cancel 95 to 132% of that contribution. For these rows, MACE scores 0 of 10, ORB 0 of 9, and MatterSim 8 of 9. The MatterSim totals all have magnitudes no larger than 0.26 meV per H, consistent with a near-cancellation problem.

This decomposition identifies which calculated component reverses the total. It does not establish a structural cause for the unusually large perpendicular contribution. We do not assign an unverified phase identity or a confinement mechanism to mp-985293.

Below the 0.99 Å boundary, the rule succeeds in only 2 of 20 evaluations across 13 pairs and 7 formulas. Across O-H evaluations without a regime threshold, it succeeds in 187 of 232. The weak-side result establishes a failure of the short-bond predictor in this dataset, not a reliable reversed rule.

### Stretch-frequency comparison with experiment

The stretch-frequency analysis compares harmonic $\Gamma$-point modes with the empirical relation between mineral O-H stretching frequencies and O···O distance reported by Libowitzky (1999). Over O···O distances of 2.50 to 2.80 Å, model-to-empirical slope ratios are 0.91 for MACE and 0.92 for both ORB and MatterSim. Structure-bootstrap 95% intervals are 0.67 to 1.07, 0.82 to 1.01, and 0.81 to 1.02, respectively.

This is consistent with the measured geometry dependence of the stretch contribution in that window. It does not validate the total isotope free energy. The comparison also mixes calculated harmonic frequencies with measured fundamentals.

Above 2.80 Å, the slope ratios become 0.67, 2.61 and 1.46. ORB and MatterSim are too steep there. Because the F01 strong regime extends to O···O distances of approximately 2.93 Å, the favourable spectroscopic comparison does not cover its full geometric range. Donor assignment and the periodic acceptor search add further uncertainty.

### Temperature dependence

At fixed geometry, agreement with the short-bond rule increases with temperature:

| Temperature | Correct evaluations | Constant-sign baseline | Correct mp-985293 evaluations |
|---|---:|---:|---:|
| 0 K | 153/212 | 145/212 | 0/28 |
| 300 K | 185/212 | 131/212 | 8/28 |
| 600 K | 210/212 | 114/212 | 28/28 |

The zero-temperature result is only modestly above its baseline. The strong room-temperature count should therefore not be described as a general zero-point rule.

For all mp-985293 rows, the stretch contribution has the predicted sign at the tested temperatures. Compensation exceeds the stretch contribution at 0 K and falls below it at 600 K. Descriptive crossover estimates lie between 431 and 506 K for MACE and between 317 and 406 K for ORB. MatterSim crosses below 300 K in most cases.

The predeclared population-wide explanation was not confirmed. The criterion that $C(600\,\mathrm K)<0.6C(0\,\mathrm K)$ in at least 80% of eligible rows was satisfied by only 98 of 212. Compensation generally decreases, but the hypothesized magnitude of its decrease failed its test.

At 600 K, 190 of 212 evaluations satisfy the quadrature qualification, including 24 of the 28 mp-985293 evaluations. Nevertheless, quadrature and direct calculations give identical signs for all headline rows at each tabulated temperature. The reported sign counts therefore do not depend on choosing one of those numerical routes.

A separate high-temperature sign comparison agrees with the force-constant trace prediction in 211 of 212 rows at 2000 K. This result followed a disclosed correction to pair orientation in the scoring script, prompted by an initial failing result. It is a sign comparison, not evidence that all modes have reached their asymptotic classical regime.

The elevated-temperature calculations describe the harmonic isotope term at fixed geometry. They do not establish phase stability or experimental accessibility at those temperatures; several relevant hydroxides and hydrates can decompose.

### Analytic estimate of the slope

The accepted M03 derivation explains the stretch contribution using a local O-H oscillator. Let $\rho=\omega_{\mathrm H}/\omega_{\mathrm D}$ and $x=\hbar\omega_{\mathrm H}/(k_{\mathrm B}T)$. Its isotope shift is

$\delta F_{\mathrm{mode}}=k_{\mathrm B}T\ln\left[\frac{\sinh(x/(2\rho))}{\sinh(x/2)}\right]$.

Using O-H and O-D reduced masses gives $\rho=1.373607$ and $1/\rho=0.728010$. If $s=-d\tilde\nu_{\mathrm{str}}/dr_{\mathrm{OH}}$ denotes stretch softening with increasing covalent bond length, the local stretch slope is

$S_{\mathrm{str}}=\frac{hc\,s}{2}\left[\coth(x/2)-\rho^{-1}\coth(x/(2\rho))\right]$.

In the stretch-dominated low-temperature limit used in M03, this becomes $S_{\mathrm{str}}\simeq0.016861s$ meV per H per mÅ when $s$ is expressed in cm$^{-1}$ per mÅ.

The repository’s own phonons give $s=19.0$ to $19.5$ cm$^{-1}$ per mÅ. The resulting local-mode estimate is 0.32 to 0.33 meV per H per mÅ, approximately 5 to 30% above the decomposed stretch slopes of 0.25 to 0.31. Differences between donor-level and structure-averaged regressions, and mixing of stretch motion with other coordinates, are plausible explanations but were not tested separately.

This estimate is not an independent experimental determination of the slope: its frequency-length input comes from the same model calculations. It explains the sign and approximate scale of the stretch term. The net slope additionally requires the opposing bend and libration contributions. M03’s simplified oscillator examples are consistent with their decreasing relative weight upon heating, but do not derive the observed temperature-dependent success counts or repair the failed F09 hypothesis.

### Exploratory AlOOH pressure prediction

For $a=$ diaspore and $b=\delta$-AlOOH, the models predict a positive isotope double difference and a smaller volume for $b$. The linearized boundary relation,

$\Delta P_{\mathrm{iso}}\simeq-\Delta\Delta G_{\mathrm{iso}}/\Delta V$,

therefore predicts a higher transition pressure for AlOOD.

The original quasi-harmonic card uses a common linear pressure fit through 10, 15 and 20 GPa for both isotopes:

| Model | AlOOH transition pressure | AlOOD transition pressure | Isotope shift |
|---|---:|---:|---:|
| MACE | 8.76 GPa | 10.09 GPa | +1.33 GPa |
| ORB | 13.00 GPa | 14.13 GPa | +1.13 GPa |

These values refer to 300 K. The MACE hydrogenous root is extrapolated below the pressure grid. The models disagree substantially on the absolute boundary while agreeing on the direction of the isotope shift. In the separate temperature-dependent quasi-harmonic calculation, the shifts at 1000 K are +0.94 GPa for MACE, +0.81 GPa for ORB, and +0.73 GPa for MatterSim.

The prediction is exploratory. The measured proton-disorder transitions at 9.0 and 13.4 GPa occur in the same pressure region and involve physics omitted from the harmonic treatment. Hydrogen-bond symmetrization observed at 18.1 GPa in AlOOH is another distinct event, not the deuterated counterpart of the disorder transition (Sano-Furukawa et al., 2018). Neither the predicted sign nor its magnitude is experimentally validated.

## Tests against experiment and independent computation

### Volume isotope effects: mixed outcome

The prediction-before-comparison volume study, F02, has mixed outcomes. For $\alpha$-AlH$_3$, the reference volume isotope effect is +1.08%, compared with +1.62% from MACE and +1.43% from ORB (Turley and Rinn, 1969). The sign agrees, but the magnitude is overestimated.

GaOOH and $\beta$-CrOOH disagree in sign with their reference comparisons, whose temperatures or cross-laboratory comparability are incompletely established. Earlier brucite and LiH comparisons reproduce the measured sign. Ice has the correct volume-isotope sign but a large magnitude error. Disordered $\alpha$-CrOOH is not counted as evidence for the harmonic model.

A volume isotope effect tests a volume derivative within a phase, whereas F01 concerns a difference between polymorph isotope free energies. F02 therefore does not validate F01. The pattern is consistent with deficiencies involving hydrogen bonding and anharmonicity, but does not isolate a unique failure mechanism.

### Differential spectroscopy: limited sign consistency

The F04 comparison between goethite and $\epsilon$-FeOOH gives a decreasing stretch frequency and an increasing assigned bend frequency, as predicted. The nominal experimental stretch shift is approximately −260 cm$^{-1}$ against a predicted −273 cm$^{-1}$; the bend shift is +290 cm$^{-1}$ against +195 cm$^{-1}$.

The stretch comparator is the midpoint of a broad 2600 to 3100 cm$^{-1}$ band reported by Thompson et al. (2020), not a measured peak. Relative to the selected goethite comparator, the full interval spans −511 to −11 cm$^{-1}$. The goethite values attributed to Liu et al. (2013) were not confirmed from that paper’s full text in the repository audit. Mashino et al. (2026) give a different reading of the band components and report spectra at pressure conditions that do not support treating all their values as ambient measurements.

The result is sign-level consistency for one assigned spectroscopic pair. It is not a measurement of the Brillouin-zone integrated compensation fraction. Diaspore versus $\delta$-AlOOH and manganite versus groutite remained inconclusive.

[CHECK: Verify the primary goethite band assignments and the relevant spectral figures before treating this comparison as quantitative.]

### Mineral D/H fractionation: ordering only

F05 compares mineral-mineral differences inferred from mineral-water fractionation, avoiding a calculated water reference. The compilation uses brucite, goethite and manganite data attributed to Xu and Zheng (1999), Yapp (1987), and Hariya and Tsutsumi (1981), with explicit secondary-source qualifications.

All 6 scored signs agree in all quantitative models, and the ordering is brucite above goethite above manganite. However, these observations represent only 2 scored mineral pairs. The ordering is assembled across different admissible temperature windows rather than from a simultaneous comparison of all minerals.

For brucite minus goethite, calculated differences are approximately 190 to 300‰, compared with measured differences of 22 to 46‰. The calculated difference decreases with temperature while the measured difference increases. The reported outcome is therefore “ordering only,” not quantitative agreement. The frequently quoted magnitude excess of approximately 5 to 10 applies to this comparison and should not be generalized to every mineral pair.

These minerals differ in composition, and brucite lies outside the F01 strong-bond regime. The test is adjacent evidence for isotope ordering, not a direct validation of the polymorph rule.

[CHECK: Verify the primary fractionation equations, temperature ranges and uncertainties. The repository records unresolved primary-source provenance for this comparison.]

### Ice phase boundaries: failed prediction

The primary F07 test concerns the isotope shift of the ice Ih-II boundary. All quantitative models predict the opposite sign to the assembled experimental comparison. Near the comparison conditions, predicted shifts range from −130 to −140 MPa for MACE, −47 to −52 MPa for ORB, and −12 to −17 MPa for MatterSim, against an inferred positive shift of approximately +12 to +15 MPa.

The verdict is a failed prediction, qualified by the measurement provenance. The principal numbers are secondary triple-point data linked to Bridgman’s work, with an inferred isotope assignment and no stated uncertainties. Converting a triple-point displacement into a fixed-temperature boundary shift introduces an additional geometric assumption (Bridgman, 1935; Herrig et al., 2018).

The secondary II-III comparison has the correct sign, whereas Ih-III also fails. Both failures involve Ih represented by ordered ice XI. Errors in hydrogen-bond geometry, the ordered proxy and omitted anharmonic or disorder contributions are plausible explanations. The comparison does not distinguish them.

### Prospective computational test: acceptance criteria not met

F11 tests the unchanged rule on newly calculated pairs. Predictions were fixed after geometry relaxation and before phonon calculations. The primary population contained 111 committed evaluations across 42 pairs and 20 formulas.

The test failed. Only 16 of 111 evaluations were counted as correct. Of the remaining population, 69 evaluations failed or were unstable and 18 failed the cleanliness criterion. These 87 numerical losses limited the maximum achievable success fraction to 21.6%, below the predeclared 75% bar.

Restricting attention to the 24 clean evaluations does not establish predictive transfer. The rule succeeds in 16 of 24; a constant negative sign would succeed in 19 of 24. That negative-sign comparator is descriptive, whereas the precommitted positive-sign baseline succeeds in 5 of 24.

The result combines computational attrition with insufficient predictive performance on the surviving primary rows. It cannot be summarized solely as a phonon-quality problem, and the frozen retrospective score does not override it. Transfer to new pairs remains unshown.

### Closest polymorph fractionation comparison: inconclusive

The later boehmite-diaspore comparison has the predicted sign at 380 °C in all quantitative models. However, the values are taken from a compilation of Graham et al. (1980), lack stated uncertainties, involve different pressures, and include a diaspore value based on only 25% exchange. The predeclared verdict is inconclusive.

This comparison illustrates the distinction between a suggestive sign and a usable test of equilibrium polymorph fractionation.

### Independent implementation

F06 recomputed the isotope double difference and its decomposition from the same cached force constants without access to the original decomposition code. Of 20 computed rows, 9 had reference rows and 11 did not. On the referenced subset, all 9 signs agree, with a maximum total free-energy discrepancy of $1.0\times10^{-9}$ meV per atom.

This is an implementation and bookkeeping check. It does not independently test the force fields, harmonic approximation or unreferenced rows.

## Discussion

### Established physics and the contribution of the screen

The direction of the stretch contribution follows established isotope physics. A stiffer O-H stretch produces a larger decrease in vibrational free energy upon replacing H with D. When longer covalent O-H bonds accompany stretch softening, deuteration preferentially lowers the free energy of the shorter-bond phase. The opposing bend and libration contributions are also established in hydrogen-bond fractionation theory (McKenzie et al., 2014, 2015).

The calculated contribution here is the outcome of that competition across same-composition crystal pairs: a net slope, a useful retrospective sign tendency, an operational regime boundary, and explicit failure cases. The local-oscillator estimate makes the stretch slope physically intelligible, but the survival of its sign after transverse-mode compensation remains a property to test for each population.

The exception is informative because the stretch term behaves as expected while the total changes sign. It shows why a bond-length rule cannot be assumed to represent the entire vibrational free energy. The temperature calculations further demonstrate that the same pair can change its isotope preference without changing geometry.

### Limits of the evidence

The threshold was selected retrospectively, and nested threshold selection addresses only part of that selection process. Shared structures and related potentials reduce the independence of pooled evaluations. Model spread is not a confidence interval and cannot expose a bias common to the models.

The numerical qualification is also narrower than physical stability. Imaginary-mode treatments, incomplete relaxation and soft-mode sensitivity remain relevant. The prospective test makes these limitations consequential: the workflow did not deliver enough admissible calculations to satisfy its acceptance criteria, and the surviving primary rows did not outperform the best descriptive constant sign.

The harmonic approximation omits tunnelling, proton disorder and explicit anharmonicity. Quasi-harmonic volume dependence does not restore those effects. The AlOOH pressure prediction lies particularly close to known isotope-dependent disorder. The spectroscopic comparison constrains one ingredient over part of the geometric range, while mineral fractionation and ice-boundary tests reveal magnitude and sign failures.

No direct, adequately qualified measurement in the assembled evidence establishes the proposed polymorph free-energy rule. The available evidence supports a computational relationship whose experimental validity remains open.

### Direct experimental tests

Equilibrium D/H fractionation between coexisting polymorphs offers a direct thermodynamic route. Define $\alpha_{a-b,\mathrm{tr}}=(D/H)_a/(D/H)_b$ in the dilute-substitution limit. The repository’s M02 bridge gives

$\Delta\Delta G_{\mathrm{iso}}=n_{\mathrm H}k_{\mathrm B}T\ln\alpha_{a-b,\mathrm{tr}}+R$,

where $R$ accounts for the distinction between trace substitution and replacing all H atoms.

The correction cannot generally be discarded because the calculation is harmonic. A single H-site type removes site-to-site heterogeneity, but does not by itself establish additivity of isotope substitution. Sufficient conditions for $R=0$ include equivalent independent sites, composition-independent substitution free energies and consistent ideal mixing. The rule of the geometric mean requires its own assumptions (Albery and Davies, 1969).

For multiple inequivalent sites, M02 separates site-variance and nonadditivity contributions. With $l_i=\ln\beta_i$, its leading site-variance term is

$R\simeq\frac{n_{\mathrm H}k_{\mathrm B}T}{2}\left[\operatorname{Var}_b(l)-\operatorname{Var}_a(l)\right]+N_b-N_a$,

where $N_p$ denotes the full-substitution nonadditivity contribution. Consequently, a trace fractionation measurement constrains the predicted full-substitution difference only when this correction is evaluated or bounded.

[CHECK: Establish or bound substitution nonadditivity for the selected AlOOH phases before identifying measured trace fractionation with the full-substitution prediction.]

A complementary test is matched reversed-bracket synthesis on AlOOH and AlOOD. The pressure medium, calibrant and temperature path should be shared, and each boundary should be approached from both phase assemblages. An opposite-sign isotope shift at matched conditions would contradict the exploratory card. A shift unresolved from zero would be a null result at the experiment’s resolution.

These measurements would test the isotope contribution more directly than comparing absolute model transition pressures. They would also distinguish a useful structural sign tendency from a quantitatively reliable isotope free-energy model.

## Conclusion

The harmonic calculations identify a positive relationship between the polymorph isotope free-energy double difference and mean covalent X-H bond-length difference. Within the retrospectively defined O-H regime, the short-bond rule succeeds in 185 of 212 model evaluations against 131 for a constant-sign baseline. Its pair-level failures are concentrated in an Al(OH)$_3$ structure whose bend and libration contributions offset or exceed the stretch term.

The result is bounded by weak-bond failure, shared model biases, numerical qualifications and a failed prospective test. Experimental comparisons provide limited consistency and substantial counterevidence to quantitative transfer. Equilibrium polymorph fractionation and matched AlOOH/AlOOD boundary measurements can test whether the calculated tendency survives beyond the present models.

## Data availability

The IsoShift source code, curated structures, analysis tables, prediction records and decision documents are available at [GitHub](https://github.com/canerganis/isoshift). The archived release is available through [Zenodo, doi:10.5281/zenodo.23578412](https://doi.org/10.5281/zenodo.23578412).

This draft is based on the repository’s `post-hackathon` branch. The repository distinguishes committed derived data from raw downloads and model checkpoints obtained separately. Data provenance and redistribution qualifications are recorded in `DATA_SOURCES.md`.

[CHECK: Confirm that the cited Zenodo release contains every post-freeze analysis and the accepted M03 derivation used in this manuscript; otherwise identify the corresponding additional archive.]

## AI-use statement

AI agents contributed to software development, computation management, literature retrieval, mathematical derivation, analysis and manuscript preparation under the author’s direction. The repository identifies Claude Opus as conductor, Claude Sonnet instances as literature agents, GPT-6 Astra and Claude Opus as mathematical checkers, and Claude Opus, GPT-6 Astra and Gemini Argon as council participants. A separate Codex implementation checked a subset of the harmonic calculations.

This manuscript draft was generated with AI assistance from repository files. Agent agreement is not treated as experimental validation. The text retains unsuccessful tests, source-access limitations, retrospective choices and disclosed corrections.

[CHECK: The author must verify the manuscript, references and numerical-source ledger before submission and confirm the final AI-use wording.]

## References

Entries below retain only bibliographic information and identifiers present in the consulted repository files. Some records are abbreviated.

[CHECK: Complete abbreviated author lists and titles from the primary publications before submission.]

Albery and Davies (1969). DOI: [10.1039/TF9696501059](https://doi.org/10.1039/TF9696501059).

Bigeleisen and Mayer (1947). DOI: [10.1063/1.1746492](https://doi.org/10.1063/1.1746492).

Bourgeois, N., Crivello, J.-C., Cenedese, P., Paul-Boncour, V., and Joubert, J.-M. (2018). “Vibration analysis of hydrogen, deuterium and tritium in metals: Consequences on the isotope effect.” Journal of Physics: Condensed Matter. DOI: [10.1088/1361-648X/aad259](https://doi.org/10.1088/1361-648X/aad259).

Bridgman (1935). DOI: [10.1063/1.1749561](https://doi.org/10.1063/1.1749561).

Du, M.-Z., et al. (2026). “Isotope effects at classical cost through mass-differentiable machine learning.” [arXiv:2610.11325](https://arxiv.org/abs/2610.11325).

Graham, Sheppard, and Heaton (1980). Geochimica et Cosmochimica Acta. DOI: [10.1016/0016-7037(80)90143-x](https://doi.org/10.1016/0016-7037(80)90143-x).

Hariya and Tsutsumi (1981). Chemical Geology. DOI: [10.1016/0009-2541(81)90070-x](https://doi.org/10.1016/0009-2541(81)90070-x).

Herrig et al. (2018). DOI: [10.1063/1.5053993](https://doi.org/10.1063/1.5053993).

Ip et al. (2012). DOI: [10.1021/jp305863n](https://doi.org/10.1021/jp305863n).

Libowitzky, E. (1999). “Correlation of O-H stretching frequencies and O-H...O hydrogen bond lengths in minerals.” Monatshefte für Chemie. DOI: [10.1007/BF03354882](https://doi.org/10.1007/BF03354882).

Liu et al. (2013). DOI: [10.1016/j.saa.2013.06.102](https://doi.org/10.1016/j.saa.2013.06.102).

Mashino et al. (2026). DOI: [10.1007/s00269-026-01355-x](https://doi.org/10.1007/s00269-026-01355-x).

McKenzie, R. H., Bekker, C., Athokpam, B., and Ramesh, S. G. (2014). “Effect of quantum nuclear motion on hydrogen bonding.” Journal of Chemical Physics. DOI: [10.1063/1.4873352](https://doi.org/10.1063/1.4873352).

McKenzie, R. H., Athokpam, B., and Ramesh, S. G. (2015). “Isotopic fractionation in proteins as a measure of hydrogen bond length.” Journal of Chemical Physics. DOI: [10.1063/1.4927391](https://doi.org/10.1063/1.4927391).

Méheut, Lazzeri, Balan, and Mauri (2010). DOI: [10.1016/j.gca.2010.04.020](https://doi.org/10.1016/j.gca.2010.04.020).

Sano-Furukawa, A., et al. (2018). “Direct observation of symmetrization of hydrogen bond in $\delta$-AlOOH under mantle conditions using neutron diffraction.” Scientific Reports. DOI: [10.1038/s41598-018-33598-2](https://doi.org/10.1038/s41598-018-33598-2).

Thompson et al. (2020). DOI: [10.2138/am-2020-7468](https://doi.org/10.2138/am-2020-7468).

Turley and Rinn (1969). DOI: [10.1021/ic50071a005](https://doi.org/10.1021/ic50071a005).

Xu and Zheng (1999). DOI: [10.1016/s0016-7037(99)00047-2](https://doi.org/10.1016/s0016-7037(99)00047-2).

Yapp (1987). DOI: [10.1016/0016-7037(87)90247-x](https://doi.org/10.1016/0016-7037(87)90247-x).

## Number sources

All paths below are relative to the IsoShift repository. Repeated quantities are listed once. Numeric identifiers, bibliographic years and algebraic coefficients are distinguished from measured or calculated results.

### Populations, methods and main results

| Number or numerical identifier used | Meaning | File read |
|---|---|---|
| 0009-0001-1397-6366 | Author ORCID | `CITATION.cff` |
| 25 meV/atom; 32 atoms; 836 structures; 965 pairs | Source-gap cut, cell-size cut and constructed population | `data/isoshift/PAIRS.md`; `README.md` |
| 521 evaluations; 220 pairs; 63 formulas | Quantitative clean covalent population | `docs/findings/F01-xh-length-rule.md`; `results/F01_cv.json`, `n_unique_pairs` |
| `medium-mpa-0`; `orb_v3_conservative_inf_mpa`; `MatterSim-v1.0.0-5M.pth`; `7net-mf-ompa` | Checkpoint identifiers | `DATA_SOURCES.md`; `isoshift/calculators.py` |
| 15.3% | SevenNet LiH frequency error motivating sign-only use | `README.md`, Method |
| 1.00782503 u; 2.01410178 u | H and D masses in decomposition | `src/isoshift_event/decompose.py` |
| $10^{-4}$ eV Å$^{-1}$; 500 steps; 9.5 Å | Requested relaxation threshold, step limit and supercell target | `src/isoshift_event/screen.py` |
| 0.01 Å | Default finite-displacement amplitude | `isoshift/phonons.py` |
| 0.01 meV/atom | Per-structure quadrature/direct cleanliness tolerance | `src/isoshift_event/decompose.py`; `docs/findings/F01-xh-length-rule.md` |
| 42 of 212; all 28 exception rows | Stored classical-limit flags | `docs/findings/F01-xh-length-rule.md`, Numerical quality |
| 1.3 Å | Covalent nearest-heavy-neighbour cut | `src/isoshift_event/decompose.py` |
| 0.99 Å; 5 mÅ; 0.97 to 1.03 Å; 0.01 Å increments | Frozen eligibility and nested threshold grid | `docs/findings/F01-xh-length-rule.md`; `src/isoshift_event/rule_cv.py` |
| Six-point quadrature | Production mass integration | `src/isoshift_event/decompose.py` |
| 182 queries | Submission-stage Valency Bond query count | `docs/story/writeup.md` |
| 300 K | Principal calculation temperature | `docs/findings/F01-xh-length-rule.md` |
| 0.11 to 0.13; 0.112, 0.117, 0.128 | Rounded range and per-model screen-wide slopes, meV/H/mÅ | `docs/findings/F01-xh-length-rule.md`, Details |
| 0.76, 0.83, 0.84 | Per-model screen-wide correlations | `docs/findings/F01-xh-length-rule.md`, Details |
| 0.132, 0.136, 0.147 | Strong-regime total slopes | `docs/findings/F01-xh-length-rule.md`; `results/F01_cv.json`, `oh_strong_slopes` |
| 0.277, 0.308, 0.293 | Strong-regime stretch slopes | Same files and block |
| −0.145, −0.171, −0.146 | Strong-regime perpendicular slopes | Same files and block |
| 50 to 56% | Strong-regime slope compensation | `docs/findings/F01-xh-length-rule.md` |
| 52/68; 64/73; 69/71 | MACE, ORB and MatterSim headline success counts | `results/F01_cv.json`, `oh_unfiltered_strong` |
| 185/212; 131/212; 84 pairs; 28 formulas | Frozen rule, baseline and population | Same block |
| 74 correct; 0 ties; 10 incorrect | Unique-pair majority outcomes | Same block |
| 183/210; baseline 131; 1.00 Å in 30/31 folds; 0.99 Å; 8/28 versus 19/28 | Nested threshold results and Al(OH)$_3$ held-out fold | `docs/findings/F01-xh-length-rule.md`; `docs/decisions/07-freeze-wording.md` |
| SevenNet 10/10 versus 7/10; combined 195/222 versus 138; 75 correct pairs and 10 incorrect | Supplementary sign votes | `docs/findings/F01-xh-length-rule.md`; `results/F01_cv.json`, `sevenn_sign_votes` |
| mp-985293; Al(OH)$_3$ | Exception identifier and composition | `docs/findings/F01-xh-length-rule.md` |
| 0.996 to 0.999 Å; 2.77 to 2.82 Å | Exception mean O-H and O···O distances | Same file |
| 95 to 132%; 0/10; 0/9; 8/9; 0.26 meV/H | Exception compensation, model outcomes and MatterSim magnitude bound | Same file |
| 2/20; 13 pairs; 7 formulas; 187/232 | Weak-side failure and unthresholded O-H result | Same file |

### Spectroscopy, temperature and analytic estimate

| Number used | Meaning | File read |
|---|---|---|
| 2.50 to 2.80 Å; approximately 2.93 Å | Spectroscopic comparison window and approximate F01 extent | `docs/findings/F03-stretch-vs-experiment.md` |
| 0.91, 0.92, 0.92; 95%; 0.67 to 1.07, 0.82 to 1.01, 0.81 to 1.02 | Stretch-slope ratios and bootstrap intervals | Same file |
| 0.67, 2.61, 1.46 above 2.80 Å | Outer-window slope ratios | Same file |
| 0, 300, 600 K; 153, 185, 210 of 212 | Fixed-geometry temperature success counts | `docs/findings/F09-temperature-crossover.md` |
| 145, 131, 114 of 212 | Corresponding constant-sign baselines | `docs/decisions/08-post-freeze-science.md`, temperature table |
| 0, 8, 28 of 28 | Exception success counts at the tabulated temperatures | Same decision; `docs/findings/F09-temperature-crossover.md` |
| 431 to 506 K; 317 to 406 K; mostly below 300 K | Descriptive exception crossovers | `docs/findings/F09-temperature-crossover.md` |
| 0.6; 80%; 98/212 | Predeclared compensation criterion and failed result | Same file |
| 190/212; 24/28 at 600 K | Numerical cleanliness counts | Same file |
| 211/212 at 2000 K | Trace-limit sign comparison after orientation correction | Same file |
| 1.373607; 0.728010; 0.016861 | Reduced-mass frequency ratio, inverse and slope coefficient | `docs/math/M03-short-bond-slope.md` |
| 19.0 to 19.5 cm$^{-1}$/mÅ; 0.32 to 0.33 meV/H/mÅ; 0.25 to 0.31; 5 to 30% | Model frequency-length input, analytic estimate, decomposed stretch range and excess | Same file |

### Pressure prediction and comparison outcomes

| Number used | Meaning | File read |
|---|---|---|
| 10, 15, 20 GPa; 300 K | Original AlOOH pressure-fit grid and temperature | `docs/findings/CARD-AlOOH.md` |
| 8.76, 10.09, +1.33 GPa | Original MACE card values | Same file, original pressure table |
| 13.00, 14.13, +1.13 GPa | Original ORB card values | Same file, original pressure table |
| 1000 K; +0.94, +0.81, +0.73 GPa | Separate temperature calculation for MACE, ORB and MatterSim | Same file, Temperature dependence |
| 9.0, 13.4, 18.1 GPa | Measured disorder transitions and H symmetrization | `docs/findings/F04-source-audit.md`; `docs/findings/CARD-AlOOH.md` |
| $\alpha$-AlH$_3$; +1.08%; +1.62%; +1.43% | Volume comparison and composition | `docs/findings/F02-blind-test.md` |
| Approximately −260; −273; +290; +195 cm$^{-1}$ | Nominal experimental and predicted spectroscopic shifts | `docs/findings/F04-differential-spectroscopy.md` |
| 2600 to 3100 cm$^{-1}$; −511 to −11 cm$^{-1}$ | Broad stretch band and resulting difference interval | Same file; `docs/findings/F04-source-audit.md` |
| 6 signs; 2 scored pairs; 190 to 300‰; 22 to 46‰; approximately 5 to 10 | Mineral fractionation counts and magnitude comparison | `docs/findings/F05-fractionation-test.md` |
| −130 to −140; −47 to −52; −12 to −17 MPa; +12 to +15 MPa | Model and inferred experimental Ih-II isotope shifts | `docs/findings/F07-ice-boundary-test.md` |
| 111 rows; 42 pairs; 20 formulas | Prospective primary population | `docs/predictions/P10_prospective.md`; `docs/findings/F11-prospective-test.md` |
| 16/111; 69; 18; 87; 21.6%; 75% | Prospective successes, numerical losses, ceiling and acceptance bar | `docs/findings/F11-prospective-test.md` |
| 24 clean rows; 16/24; 19/24; 5/24 | Clean-subset rule and constant-sign comparisons | Same file |
| 380 °C; 25% exchange | Inconclusive boehmite-diaspore comparison | `docs/findings/F12-boehmite-diaspore.md` |
| 20 computed; 9 referenced; 11 unreferenced; 9 agreeing signs; $1.0\times10^{-9}$ meV/atom | Independent implementation results | `docs/findings/F06-independent-replication.md` |

### Equations, identifiers and reference metadata

| Numerical content | File read |
|---|---|
| Harmonic factors $1/2$; mass-matrix powers $-1/2$; normalized weight sum; mass-integral factors $1/4$ and $1/2$; zero-temperature and sign conventions | `docs/math/M01-isotope-formulas.md` |
| Local-oscillator factors $2$, $1/2$ and inverse frequency ratio | `docs/math/M03-short-bond-slope.md` |
| $R=0$, site-variance factor $1/2$, and linearized pressure-shift relation | `docs/math/M02-bigeleisen-bridge.md` |
| F01, F02, F04, F05, F06, F07, F09, F11, M02 and M03 | Corresponding finding and mathematics filenames listed above |
| GPT-6 | `docs/story/writeup.md`; `docs/math/M03-short-bond-slope.md` |
| 10.5281/zenodo.23578412 | `CITATION.cff`; `README.md` |
| Albery and Davies, 1969; 10.1039/TF9696501059 | `docs/math/M02-bigeleisen-bridge.md` |
| Bigeleisen and Mayer, 1947; 10.1063/1.1746492 | Same file |
| Bourgeois et al., 2018; 10.1088/1361-648X/aad259 | `docs/story/writeup.md`, References |
| Bridgman, 1935; 10.1063/1.1749561 | `docs/findings/F07-ice-boundary-test.md` |
| Du et al., 2026; arXiv:2610.11325 | `docs/story/writeup.md`, References |
| Graham et al., 1980; 10.1016/0016-7037(80)90143-x | `docs/findings/F12-boehmite-diaspore.md` |
| Hariya and Tsutsumi, 1981; 10.1016/0009-2541(81)90070-x | `docs/findings/F05-fractionation-test.md`; `data/isoshift/fractionation_HD.csv` |
| Herrig et al., 2018; 10.1063/1.5053993 | `docs/findings/F07-ice-boundary-test.md` |
| Ip et al., 2012; 10.1021/jp305863n | `docs/story/prior_art_recheck_2026-10-22.md` |
| Libowitzky, 1999; 10.1007/BF03354882 | `docs/story/writeup.md`, References |
| Liu et al., 2013; 10.1016/j.saa.2013.06.102 | `docs/findings/F04-differential-spectroscopy.md` |
| Mashino et al., 2026; 10.1007/s00269-026-01355-x | Same file |
| McKenzie et al., 2014; 10.1063/1.4873352 | `docs/story/writeup.md`, References |
| McKenzie et al., 2015; 10.1063/1.4927391 | Same file |
| Méheut et al., 2010; 10.1016/j.gca.2010.04.020 | `docs/story/prior_art_recheck_2026-10-22.md` |
| Sano-Furukawa et al., 2018; 10.1038/s41598-018-33598-2 | `docs/story/writeup.md`, References |
| Thompson et al., 2020; 10.2138/am-2020-7468 | `docs/findings/F04-differential-spectroscopy.md` |
| Turley and Rinn, 1969; 10.1021/ic50071a005 | `docs/findings/F02-blind-test.md` |
| Xu and Zheng, 1999; 10.1016/s0016-7037(99)00047-2 | `docs/findings/F05-fractionation-test.md`; `data/isoshift/fractionation_HD.csv` |
| Yapp, 1987; 10.1016/0016-7037(87)90247-x | Same files |