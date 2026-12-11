# Paper (methods sections): open points

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Written 2026-12-10, after drafting the Orbital reordering, Reference Space
parameters and Systems and Computational Details sections of
`LaTeX_projects/QICAS_implementation_paper/main.tex`. Each point is a claim now
in the text that rests on an assumption or on thin evidence.

## Orbital reordering (`sec:orbOrd`)

1. **No NONE / ENTROPY / HYBR comparison exists.** All 1361 production logs use
   `HYBR` (`source_code/latest_change.md`). The text says ENTROPY converges
   fastest but can change the active electron count, and that HYBR keeps both
   the count and most of the speed. Neither claim is backed by a run yet. The
   red note points to the SI for numbers.
2. **HYBR keeps the electron count only approximately.** It swaps orbitals of
   similar occupation, so `N_ActEl` can still drift. Drift has been seen, e.g.
   9.96 for an (8e,8o) target (Cu2O2 findings §1) and 11.99 in the robustness
   grid. The notes blame the minimiser, not HYBR, but the text does not mention
   these cases.
3. **"F_QI has local minima" (line ~384).** This is an inference from the
   dependence on the starting space. No run shows two starts converging to
   different F_QI values.

## Reference Space parameters (`sec:param_default`)

4. **"Reference about twice the target" is wrong for O2.** The text gives
   (12e,32o) for (12e,8o), which is 4×. Cu2O2 is 1.75× (56/32) and 2–3×
   (29–42/14). Reword it to "two to four times" or drop the ratio.
5. **conv_thresh 1e-2 vs 1e-8 "same orbitals".** The direct evidence is
   1e-4 vs 1e-8 at m = 128 (FQI 0.1923 vs 0.1930, findings §3). O2 has an
   m = 32 scan at 1e-2 vs 1e-8: check that it gives the same result before
   citing 1e-2.
6. **Bond-dimension floor.** The text says m = 4 fails and m ≥ 8 is fine
   (40o reference, findings §15). The 56o m = 16/32 failures were stuck runs,
   not a floor (§23 correction). The recommendation "start at m = 16–32, then
   lower m" is the authors' advice, not a tested protocol.
7. **"One or two sweeps was not usable."** This comes from the m = 512
   pathology (findings §3, §9), where the run stops early for reasons that are
   not understood. It may be a QCMaquis issue, not a general rule.
8. **80–99.9 % of wall time in the reference.** Taken from the Cu2O2
   (8e,8o)/(16e,14o) timings. Check it still holds for the (28e,32o) batch,
   where the target DMRG at m = 256 takes hours.

## Systems and Computational Details (`sec:comp_details`)

9. **QICAS settings for Cu2O2** (step 0.5, θ_max 0.2, level shift 1e-3,
   thresholds): the old bullet list gave them for O2 only. The text assumes
   they are the same for Cu2O2.
10. **Content of the (16e,14o) target "A".** The text calls it "in-plane". Its
    orbital list (Cu 3d / O 2p?) is not written down anywhere in the notes.
11. **Sweep threshold of the m = 256 target DMRG-CI/SCF (28e,32o).** Known
    (1e-6) only for F00, `243708`. Left out of the text.
12. **(28e,32o) target DMRG not converged in m.** m128 → m256 still lowers the
    energy by 0.6–1.0 eV, and m = 512 runs are broken. The text gives m = 256
    as the target setting with no caveat.
13. **DMRG-SCF from QICAS orbitals is missing at F60 and F100** (`02_copperox_runs.md`,
    `qicasDMRGSCF_m256`). Check that the purple curve in `fig:Cu_profile`
    really has six points.
14. **Dropped from the old list:** the (8e,8o) target, the 23/40/56/80-orbital
    references, m up to 512, and the VQZP / large-basis checks. Decide whether
    any of them goes into the SI.
15. **O2 triplet on closed-shell RHF orbitals,** with an RHF single-determinant
    DMRG start guess. This is what the inputs do. It may need one sentence of
    justification in the text.

---

## Answers from the calc data (2026-12-10)

Checked against the logs in `calc_result/` (all three snapshots). Scripts are in the session
scratchpad (`parse_qicas.py`, `o2_overlap.py`, `orb_character.py`, `timing_16e14o.py`); they are not saved in the project.
1393 distinct `&QICAS` modules were parsed: 249 Cu2O2, 1103 O2 (780 scan + iterscans), 41 old tests.

1. **Confirmed: no comparison exists.** Every production module has `INITord = ITMOde = HYBR`,
   `ORDEr_each = 1`. The only non-HYBR runs are 3 old `AASS` tests and 7 very early O3/BeH2 runs
   with the old "reordering by occupation". Neither is usable. Cheapest test: re-run `&QICAS`
   (seconds) with NONE / ENTROPY / HYBR on stored RDMs. `results_state.0.h5` exists only for the
   iterscan refs (O2 1.2075 Å). An O2 m4 reference at triplet 1.50 Å takes minutes and is the most useful case (see 2).
2. **HYBR does change the electron count, and it causes the O2 spikes.**
   * Cu2O2 (249): median |N_act − n| = 0.005, p90 0.017. Only 2 are > 0.2: `220393` (6.88→7.05
     for 8e; stuck 56o m8 reference) and `219698` (8.95 before any reordering; m512 pathology). Both are broken references, not HYBR.
   * O2 (780): median 0.017, p90 0.05, always *below* n (typically 11.9 for 12e). **7 points lose
     a whole electron** (10.99 for 12e, 6.99 for 8e). All are triplet at 1.50 or 1.60 Å, and they are exactly the
     9–11 eV "spikes" of `06_o2_runs.md` items 3, 9 and 10. They are also the only points with
     CASCI − CASSCF > 3 eV. In 6 of the 7 the jump happens at the *initial* HYBR swap; in `222599` it happens at the step-2 reorder.
   * Mechanism (`242386`): the singly occupied π* has n = 0.978 < 1, so HYBR puts it in the
     "weakly occupied" half. Its entropy is low (0.138), because a high-spin singly occupied orbital is
     nearly pure α. A virtual with s = 0.186 is swapped in, and one electron leaves the active space. **The split at
     n_i = 1 fails for open-shell (high-spin) orbitals.** The text must say this. It is also a code fix (e.g. a
     separate open-shell class, or keep orbitals with |n−1| < δ in place).
   * The "9.96 for (8e,8o)" case (`219449`) is deleted from disk; it was a broken 63o reference.
3. **No direct evidence.** No two QICAS runs share an RDM but start differently (the iterscans share the
   start too). The O2 1-electron cases are converged F_QI stationary points with the wrong N_act.
   That is consistent with local minima, but each has its own RDM, so its F_QI cannot be compared. Soften to
   "can have" or test it together with item 1. Related, but about energy and not F_QI: DMRG-SCF from QICAS
   orbitals and from HF orbitals ends 4–11 mEh apart at m256 (different minima).
4. Ratios: O2 (12e,32o)/(12e,8o) = 4×, /(8e,6o) = 5.3×. Cu2O2 (16e,14o): 29o 2.1×, 36o 2.6×,
   42o 3.0×. (28e,56o)/(28e,32o) = 1.75×. → "about two to four times" (1.75–5).
5. **Supported, with a caveat for the O2 triplet.**
   * Cu2O2 (16e,14o) A on 29oop, m16, 1e-2 vs 1e-8: active-space |det S| ≥ 0.988 (median ~0.9985).
     QICAS CASCI differs by −4.2…+4.4 meV at all 6 geometries. This is the direct evidence to cite.
   * O2 m32, 1e-2 vs 1e-8: |det S| ≥ 0.984 (median 0.9998 S, 0.9990 T). Singlet CASCI is within
     −22…+73 meV, but the triplet CASCI is up to +357 meV (median +65) higher with 1e-2. The CASCI is very sensitive to tiny
     orbital changes. So: "nearly identical active spaces" holds, "same energy" holds for Cu2O2 and the O2 singlet only.
6. The data supports rewording to: "m = 16 was enough in all three systems; m = 8 sometimes was not
   (O2 triplet lost CASSCF points; Cu2O2 (16e,14o) m8 off by up to 15 mEh at F80–F100); m = 4 never was
   (40o +7.9 eV; O2 gap median 0.56 vs 0.15 eV)." Caveat: single low-m runs can get stuck
   (56o `220026` m16, `220025` m32, ~14.5 eV); check against a contained space at the same m.
   "Then lower m" is untested advice.
7. **The sentence contradicts the paper's own data. Rewrite it.** Every (16e,14o) reference in
   `fig:Cu_refspace_m_scan` (29o/29oop/36o/42o, 1e-2) stopped after **2–3 sweeps** (one 4), and
   every (28e,56o) reference after **2–3** (props.h5 `status/sweep`; F40 m16 = 2). The 1e-8 equivalents
   ran 3–16 sweeps and gave the same answer (item 5). What failed: **1 sweep** (O2 16e32o m8 tol 1e-1: gaps
   0.47/0.68 eV), and the m512 early stop (a QCMaquis issue, §10). Suggested text: "2–3 sweeps at 1e-2 sufficed;
   a single sweep did not."
8. **80–99.9 % does not hold for the paper's systems.** Reference share of wall time:
   * O2 CASCI route: median 91–98 %.
   * Cu2O2 (16e,14o) CASCI route: 65–90 % (median 71 % 29o, 76 % 29oop, 79 % 36o, 86 % 42o).
     With the QICAS CASSCF instead: 13–68 %.
   * (28e,32o): **27–52 %**. The m256 target DMRG dominates (F00 m64 route 1.90 h, ref 40 %; m16 routes
     27–40 %; figure composites ~39–52 %). The QICAS step is 0.4–3 %.
   Reword as "the reference dominates when the target is a CASCI; with a large DMRG target the final DMRG costs as much or more".
9. **Confirmed for every run.** All 249 Cu2O2 and 1103 O2 modules: STEP 0.5, θ_max 0.2, LEVE 1e-3,
   gradient threshold 1e-6, COTH 1e-9, max 1000 iterations, HYBR/HYBR every iteration. (O2 iterscans vary only
   the iteration cap.) Note: 9 Cu2O2 and 79 O2 runs stopped on the gradient, and 74 + 285 on the cap
   (the O2 cap count includes iterscans). The "always stops on |dFQI|" in 02 is outdated.
10. A = `Inactive 7 4 4 2 5 3 2 1`, `Ras2 4 0 3 0 4 0 3 0`: only ag/b2u/b1u/b3g, so it is in-plane
    (out-of-plane = b3u/b1g/b2g/au). Mulliken character of its SCF orbitals at F00 (dominant):
    7 Cu 3d (Cu–O σ mixtures), 3 O 2p, 2 Cu 4s, 2 Cu 4p. At F100: 6 Cu 3d, 5 O 2p, 2 Cu 4s, 1 Cu 4p. No Cu 4d and
    no O 3p on SCF orbitals. QICAS orbitals (36o m64, 29o m16) mix in O 2s and O 3p. The plain CASSCF
    rotates O 2s, Cu 3p and O 3s into the window (the §32 failure). → "in-plane Cu 3d/O 2p plus Cu 4s/4p".
11. **Known for all runs.** Every (28e,32o) target DMRG-CI and DMRG-SCF (m128/m256, HF and QICAS start) uses
    `conv_thresh = 1e-6`, `nsweeps = 100` (the m128 CI uses 60). The m512 steps use 1e-8/200 or 1e-6/130.
    References: 1e-2, `nsweeps = 10`. **Also fix in the O2 text:** the Jacobi–Davidson and final SVD
    truncation thresholds are `0.100E-10` = **1e-11**, not 1e-10 (same in the Cu2O2 logs).
12. Lowering from m128 to m256 (eV), F00…F100:
    * QICAS-orbital CI: 1.00, 0.68, 0.69, 0.60, 0.61, 0.59.
    * HF CI: 0.28, 0.27, 0.18, 0.80, 0.11, 0.13.
    * HF DMRG-SCF: 1.4–2.3. QICAS DMRG-SCF: 1.2–1.8.
    The profile also moves: QICAS CI F00 rel. F100 is 30.8 → 21.5 kcal/mol, QICAS DMRG-SCF 43.6 → 33.6.
    A caveat is needed: "not converged in m; relative energies change by up to ~10 kcal/mol from m128 to m256".
    F20–F100 m256 CI values are restarts in the m128→m256 chain; F00 is a cold run.
13. **Resolved: the figure has six points.** `qicasDMRGSCF_m256` F60 = `249794` (−3455.89658827) and
    F100 = `249604` (−3455.89833470) are archived and ended `_RC_ALL_IS_WELL_`. `cu2o2_28e32o_profile_cost_2col_data.csv`
    uses them (F60 0.00174643 Eh ✓). `02_copperox_runs.md` and `28e32o_trajectory.csv` are stale.
    All six `qicasDMRGSCF_m128` (`5780742`, `5781253`–`5781257`) have also finished, so "not run yet" is stale.
    QICAS-start minus HF-start DMRG-SCF: m256 −4.0…−10.7 mEh (matches the caption's 4–11); m128 −0.9…−37.6 mEh.
14. Open (author decision). What exists: (8e,8o) target on 23/29/40/56/80o; m 4–512; VQZP and
    large-basis F00 (§26); the C1 point (§28); B1/B2 targets (§29); (20e,18o) (§31); O2 26o/16e32o scans.
    Strongest SI candidates: the m-ladders (§15/§23) and the 1e-2 vs 1e-8 pair (item 5).
15. O2 inputs: the SCF is closed-shell RHF (S = 0) for both spins. The DMRG start is **not** the RHF determinant
    for the triplet. It is `SOCC = 22222uu0…` (two singly occupied π*, high-spin) on RHF orbitals. The singlet uses
    `222222 0…`. Fix the text. Suggested justification: the same spin-restricted orbitals for both states, so the
    two spin states differ only in the correlated steps.

## Cost table (`sec:cost_estimates`, `\paragraph*{Calibrated.}`): discussion point (2026-12-11)

To go into the discussion of the measured cost table (`12_cost_table.md`):

* **[cluster]** **Wall times vary between nodes by up to ~2.4×.** The identical (8e,8o) CASSCF takes 7–19 s depending on
  the node (findings §13). Absolute times are therefore not comparable across batches. A ratio is reliable only
  when the route and the CASSCF ran in the **same job**.
* **[cluster]** **27 of the 76 groups have no in-job CASSCF, and 2 have one for only some runs** (column "own baseline"). Their
  CASSCF time is the median from other jobs at the same geometry, so route and CASSCF ran on different nodes
  and the ratio can be off by up to that factor.
* **[cluster]** **The borrowed groups are mostly the large-target ones** that carry the paper's claim: every (20e,18o) and
  (28e,32o) group, (16e,14o) on 36o (m32/64), 42o, 60o and the C1 62o reference, and (8e,8o) on 80o. The
  ratios < 1 there (0.08–0.4) are large enough that a 2.4× node factor does not flip them. Close to 1, as with
  (16e,14o) on 36o (0.9–1.0), the sign of the advantage is within node noise.
* Fix, if needed: rerun the plain CASSCF in the same job as the route (it is ~10 s for (8e,8o), but 26–77 h for
  (20e,18o)), or normalise by a common step such as SCF/seward time per job.
* **Per-term calibration (done 2026-12-11, `12_cost_table.md`, last section), with every K counted from the logs
  (K_mac, Davidson iterations for CASSCF and CASCI, sweeps, QICAS steps), not absorbed into c₀.** The single-c₀ model
  overestimates the QICAS-CAS advantage ~5× for (16e,14o) (model 11.8 vs measured ~2.1 on 29o); the per-term model
  matches (2.0–2.25). The bound is K_mac·K_CI^SCF/K_CI^CASCI ≈ 30·6.4/18 ≈ 11, not K_mac = 30. Fitted: c₀ = 5.6×10⁶,
  c_sw = 5.4 (N⁴o-op units), CI 0.5 per o⁴·N_det per Davidson iteration, k_Q = 18. `tab:scaling`, Eq. speedup_bound
  and the three "regimes" paragraphs need recomputing. Author decision: switch the paper to the per-term model?
