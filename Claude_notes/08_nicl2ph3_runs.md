# NiCl2(PH3)2 planar -> tetrahedral scan

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Neutral Ni(II) d8, 98 e. 10 geometries in `Implementation_data/NiCl2PH3/NiCl2PH3_2_scan/`
(`gen.py`): Cl-Ni-Cl = P-Ni-P closed together 180 -> 108 deg in 8 deg steps, bond
lengths interpolated, C2v throughout (C2 along z; Cl in xz, P in yz).
**Molcas C2v irrep order: a1 b1 a2 b2** (GATEWAY, `group = full`).

## Runs

| job | what | basis | status |
|---|---|---|---|
| `232573` | SCF probe, ang180 | VTZP (H VDZP) | done: 17 SCF iterations, E = -3127.6221 Eh |
| `232574`–`232583` | (16e,13o) singlet CASCI + CASSCF on SCF orbitals, all 10 points, old window `Ras2 6 3 1 3` | VDZP | **deleted 2026-11-09**, superseded by `232685`–`232696` (5 3 2 3) |
| `232631_0-9` | (16e,13o) **triplet** CASCI + CASSCF on the same RHF SCF, all 10 points, one run per point holding all four C2v symmetries (targets `16e13oTA1/TB1/TA2/TB2`) | VDZP | done 2026-11-06 |
| `232641_0-9` | (16e,13o) singlet CASCI + CASSCF, **no symmetry** (`Inactive 41`, `Ras2 13`) | VDZP | done 2026-11-06 |
| `232642_0-9` | (16e,13o) triplet (one root, any spatial symmetry) CASCI + CASSCF, **no symmetry** | VDZP | done 2026-11-06 |

**[cluster]** Inputs from `py4qiqas/make_nicl2_base_inputs.py`, job list `prep_dir/joblist_16e13o_base.txt`.

### Archive (2026-11-06)

Same layout as CopperOx, filed by `py4qiqas/sort_results.sh Implementation_data/NiCl2PH3`
(its geometry tag now also reads `ang<deg>`):

* `casscf_and_ci_runs/ANO-RCC-VDZP/16e13o/C2v/<run>/` -- log, both baseline `.h5`,
  the post-run plots. **Unlike CopperOx, each also keeps `<run>.no_qicas_scf.h5`**
  (copied by hand): the SCF is where this scan goes wrong (below).
* `scf_runs/Ni-Cl-P-ANO-RCC-VTZP_H-ANO-RCC-VDZP/C2v/NiCl2PH3_ang180_scfprobe_232573/`
  -- the VTZP SCF probe, kept apart: other basis, no RASSCF, `sort_results.sh` skips it.
* Analysis: `py4qiqas/nicl2_baseline_scan.py <run dirs>` ->
  `analysis/ANO-RCC-VDZP/C2v/nicl2_16e13o_baseline_{scan.csv,casscf_iterations.csv,energies.png,timings.png,casscf_convergence.png}`.

### What the (16e,13o) baseline scan shows (2026-11-06)

1. **180°–132° are one smooth CASSCF curve**, rising 0.86 eV towards tetrahedral.
   CASSCF lies 4.6–4.8 eV below the CASCI on SCF orbitals; SCF->CASCI recovers only
   0.15–0.2 eV. The CASCI is the predicted "do nothing" point.
2. **The CASSCF does rotate the 3d in**: Mulliken Ni d summed over the active
   orbitals goes from ~1.05 (CASCI = SCF window) to ~7.85 (all five 3d plus a
   partial 3d' shell). The CASSCF space shares only ~18 % with the SCF window
   (Σσ²/n of the active-active overlap; |det S| is 0 at every point).
3. **The SCF changes state at 124°**: doubly occupied per irrep (a1 b1 a2 b2)
   go from 20 12 5 12 (180°–132°) to 21 12 5 11 (124°–108°); SCF energy jumps
   +1.24 eV off the trend. With fixed `Inactive`/`Ras2` the window then holds a
   different configuration.
4. **On that SCF, the CASSCF at 124° and 108° lands in the wrong solution**:
   Ni d in the active space only 2.6 / 2.1, 10–11 of 13 orbitals inert, energies
   3.7 / 4.0 eV above the planar minimum. 116° found the 3d solution (Ni d 7.85,
   +1.49 eV) but needed **170 macro-iterations**, ~120 of them on a 2.2 eV plateau
   (`_casscf_convergence.png`). Points 124°–108° are **not usable baselines**;
   the 116° value is plausible but unconfirmed. Fix before using: start
   124°–108° from the converged 132° CASSCF orbitals (or impose the 20 12 5 12
   SCF occupation), and the triplet is still the missing physics there.
5. **[cluster]** **Cost**: 2–4 min a point, CASSCF is ≥ 85 % of it at 2–5 s per macro-iteration.
   180° (21 min, 35 s/it) and 164° (10 min, 13 s/it) are node noise -- same
   iteration counts, slower iterations.


## (16e,13o) without ALTER

Ni 3d (8,5) + 4 sigma donors (8,4) + Ni 4s4p (0,4). Per irrep (a1 b1 a2 b2):
**`Ras2 = 5 3 2 3`**, `Inactive = 17 10 4 10` (RHF occupied 20 12 5 12 at ang180).

**The C2v window is 5 3 2 3, not 6 3 1 3 (2026-11-09).** The first scans used
6 3 1 3. The C1 runs showed the lowest (16e,13o) singlet puts one more orbital in
a2 (the correlating partner of the a2 3d xy) and one fewer in a1. The 5 3 2 3 C2v
singlet (`232685`–`232696`) lies below the 6 3 1 3 one at **every** point: 0.87-0.96
eV at 180°-132°, 2.1-3.4 eV at 124°-108°, where 6 3 1 3 lost the Ni 3d (Ni d 2.0-2.6
vs 8.7-8.8). The 6 3 1 3 singlet baselines were deleted and the 5 3 2 3 series took
their tag: `casscf_and_ci_runs/ANO-RCC-VDZP/16e13o/C2v/` now holds the `_w5323_` runs,
their files renamed `.16e13oW_*` -> `.16e13o_*`. Their logs are unchanged and still say
`16e13oW` in the `>>> COPY` lines; `nicl2_baseline_scan.py` falls back to the one
`*_no_qicas_cas{CI,SCF}` block when the tag does not match (`pick_block`).
**The C2v triplets `16e13oT{A1,B1,A2,B2}` (`232631`) still ran 6 3 1 3**, and
`make_nicl2_base_inputs.py` still writes `RAS2 = "6 3 1 3"`: use 5 3 2 3 for any new
C2v input. The comparison zero (C2v singlet CASSCF, 180°) moved down 0.96 eV with
this, so `nicl2_series_comparison.csv` numbers from before 2026-11-09 are 0.96 eV lower
than now for every series.

**The ang180 SCF says this space is not HF-friendly** (`py4qiqas/mo_character.py`):
in every irrep the occupied Ni 3d lie *below* the Cl/P lone pairs (a1: 3d z2 is
orbital 16, the HOMO 20 is a Cl pi pair; b1/b2: 3d at 9, top occupied 11-12 are
Cl/P lone pairs; a2: 3d at 3, HOMO 5 is Cl). The lowest virtuals are Ni 4s (a1 21)
and then P-H sigma*, with Ni 4p spread thin over many virtuals. Counted by irrep in
SCF order, the window therefore holds mostly ligand orbitals: the CASCI is a
"do nothing" point, and the CASSCF must rotate the 3d in itself. Check every
CASSCF for a collapsed or wrong space (findings §20) before using it as a baseline.
The orbital analysis is from the VTZP probe; the baseline runs use VDZP.

**[cluster]** Triplet (2026-11-06, `232631`): inputs `prep_dir/*_16e13o_trip.inp` from
`make_nicl2_base_inputs.py --triplet`, FAMILY=16e13o_trip. Same RHF singlet SCF and
window as the singlet, so singlet and triplet share orbitals; that also means the
SCF occupation flip at 124° (above) hits the triplet too. All four symmetries run
because which 3T1 component is lowest is not known in advance. Each symmetry is a
separate target, so `sort_results.sh` files it under `casscf_and_ci_runs/ANO-RCC-VDZP/16e13oT<irrep>/C2v/`.

### No-symmetry scans (2026-11-06, `232641`, `232642`)

`make_nicl2_base_inputs.py --nosym [--triplet]`, families `16e13o_base_nosym` /
`16e13o_trip_nosym`. `group = nosym`, **Inactive 41, Ras2 13**: same size as the C2v
window, but RASSCF then slices the energy-ordered SCF orbitals. Checked on the C2v
singlet SCF orbitals, before the runs: that slice shares **12 of 13** orbitals with
the C2v window at every point, and the upper cut (orbital 54/55) sits in a
**0.03–0.20 eV** gap at 180°–132° (1.1–1.2 eV at 124°–108°). By the findings §27
rule this is a poor C1 window, so the CASCI may not match the C2v one even where
the SCF is the same. A difference between C1 and C2v CASSCF is still meaningful:
the C1 singlet/triplet is the lowest root of *any* spatial symmetry, and in C1 the
CASSCF can rotate orbitals across irreps. Sorted runs land under `16e13o/C1/` and
`16e13oT/C1/`.

### Triplet and no-symmetry results (2026-11-06)

All 30 jobs finished; 28 sorted. **Not sorted**: `232635` (156°, 3B1 CASSCF hit
200 iterations; only 3A1 done) and `232631` (108°, 3A2 CASSCF at 200 iterations;
3B2 never ran). Analysis: `nicl2_baseline_scan.py` once per series, then
`py4qiqas/nicl2_compare_series.py` puts every series on one zero (C2v singlet
CASSCF, 180°) -> `analysis/ANO-RCC-VDZP/nicl2_series_comparison.{csv,png}`.

1. **Starting each CASSCF from the SCF picks a solution at random.** 24 of 66
   CASSCF points hold < 5 Ni 3d in the active space (2–3 instead of ~8.7) and sit
   1–7 eV high. They are scattered through every series, not confined to the
   SCF flip at 124°: e.g. 3A1 is wrong at 180°, 140° and 132° but fine at 172°–148°.
2. **C2v, good points only:** the singlet rises 0 -> 1.49 eV (180° -> 116°); the
   3A1/3B1/3A2 triplets are near-degenerate (1.17–1.19 eV at 172°) and fall to
   ~0.6 eV at 124°–116°. **Singlet/triplet crossing at ~140°** (S 0.60, T 0.70–0.77).
3. **C1 lies ~1 eV below C2v for both spins** (S: −0.96 vs 0.00 at 180°; T: 0.06 vs
   0.70 at 140°). Unresolved whether that is a lower state of another symmetry or
   orbital symmetry breaking that the C1 CASSCF can do -- **resolved below: neither,
   it is a different irrep distribution of the 13 orbitals.** C1 and C2v numbers do not mix. Within C1 the
   triplet stays above the singlet down to 140°, gap 2.1 -> 0.4 eV.
4. Fix for all of this: follow the scan, each point's CASSCF started from the
   previous point's converged orbitals.

### C1 scans in detail (2026-11-06)

`py4qiqas/nicl2_c1_symmetry.py <h5>` gives the C2v irrep of every active orbital
of a C1 run: it applies C2(z), sigma_xz and sigma_yz to each MO and reads the
characters. `py4qiqas/nicl2_c1_focus.py` -> `analysis/ANO-RCC-VDZP/C1/nicl2_C1_focus.{csv,png}`
(CASCI, CASSCF and the T-S gap, zero = C1 singlet CASSCF at 180°).

1. **The C1 singlet is 0.96 eV below the C2v singlet because its active space is
   distributed 5 3 2 3 over (a1 b1 a2 b2), not 6 3 1 3.** Every active orbital is
   ≥ 99.9 % one irrep from 180° to 140°, so nothing is broken. The occupied part is the
   same (3 2 1 2), so `Inactive` stays 17 10 4 10. One a1 virtual is swapped for an
   a2 one, the correlating partner of the a2 3d (xy). **The C2v window is the wrong
   choice:** a C2v run with `Ras2 = 5 3 2 3` should reproduce the C1 energy, which
   is the test to run.
2. **The C1 RHF switches occupation at 132°** (+1.8 eV jump in E_SCF), one point
   earlier than C2v (124°). The singlet CASSCF is wrong at 132°/124° (Ni d 0.18,
   orbitals mixed 50/50 a2/b2). At 116°/108° it is a good solution again (5 3 2 3,
   pure), 2.0–2.2 eV up.
3. **Triplet C1:** good at 180° (7 1 2 3) and 164°/156° (6 2 2 3; open shells b1 + a1
   -> 3B1). At 148°/140° the Ni d is in, but the orbitals mix a1/b1 (purity 0.62–0.69).
   That is a broken-symmetry mixture of near-degenerate 3T1 components, not a C2v
   state. 172° and 132°–108° are wrong solutions.
4. **T-S gap (CASSCF, both good): 2.10 / 1.06 / 0.83 eV at 180 / 164 / 156°.** No
   crossing is resolved in C1. The broken triplet at 140° (1.02) sits 0.38 eV above
   the singlet (0.64).
5. CASCI on RHF orbitals carries no information on the spin state. The triplet
   CASCI is 6.3–6.9 eV above the singlet one, with closed-shell RHF orbitals and no
   3d in the window.

### Follow-up runs (submitted 2026-11-06)

Inputs from `py4qiqas/make_nicl2_followup_inputs.py`.

| job | what | target tag |
|---|---|---|
| `232685_0-9` | C2v singlet, **Ras2 5 3 2 3**, Inactive 17 10 4 10, else identical to `232574`–`232583`. Test: does it reproduce the C1 singlet (−0.96 eV vs 6 3 1 3)? | `16e13oW`, now `16e13o` (C2v) |
| `232686` | C1 singlet **scan-following**: one job runs 180° -> 108°; each CASSCF starts from the previous point's converged CASSCF | `16e13oF` |
| `232687` | the same chain for the C1 triplet | `16e13oTF` |

**[cluster]** The chains run `prep_dir/QICAS.molcas_follow_chain.slurm`, which passes the orbitals
through `follow_guess/<FAMILY>.guess.h5`. A failed point keeps the last good guess
(logged in `Slurm_sbatch.log` as `chain ...`). CASSCF `Iterations = 400 100`. The point
01 CASSCF starts from the SCF, so it should repeat `232643`/`232652` (S 0.00, T 2.10 eV).

### Archive state (2026-11-06, evening)

**[cluster]** Sorted into `casscf_and_ci_runs/ANO-RCC-VDZP/`: `16e13o/{C2v,C1}`, `16e13oT/C1`,
`16e13oT{A1,B1,A2,B2}/C2v` (8 points each) and `16e13oW/C2v` (9 points; 172°
`232689` was still running). Every archived folder also holds its
`no_qicas_scf.h5`. The unconverged C2v triplet runs `232635` (156°) and `232631`
(108°) are kept whole in `instructive_fails/`; their converged halves (3A1 at
156°; 3A1, 3B1 at 108°) are not in the archive. Loose run folders and molcas
scratch of every finished job were deleted after a byte-for-byte check against the
archive. The chains (`232686`, `232687`) and `232689` are untouched until they end.

**Result of the 5 3 2 3 test:** the C2v CASSCF reproduces the C1 singlet to 1 meV
at 180°–140°. Through 132°–116° it stays a smooth Ni-3d solution (−0.05, 0.27,
0.62 eV; zero = old C2v 180°), where 6 3 1 3 C2v and independent C1 runs both
fail. At 108° it jumps to 2.36 eV with Ni d still active (7.86): a different
solution, 1.3 eV above the C1 run. **5 3 2 3 replaces 6 3 1 3 as the C2v window.**

### Archive state (2026-11-09)

The follow chains `232686` (`16e13oF/C1`) and `232687` (`16e13oTF/C1`) and the 172°
5 3 2 3 point `232689` are sorted, loose folders deleted after a byte-for-byte
check; `no_qicas_scf.h5` copied by hand as before. `16e13oW` no longer exists: the
5 3 2 3 series is the C2v `16e13o` (see "(16e,13o) without ALTER"). The `16e13o/C2v`
analysis files are regenerated from it; `*_baseline_energies.png` now has the energy
panel only (the "what each step recovers" panel was dropped).

**Follow chains:** the C1 singlet chain keeps the Ni 3d and the 5 3 2 3 distribution,
symmetry-pure, at all 10 points and equals the C2v 5 3 2 3 series to 0.01 eV at
180°-116°. At 108° it is 1.3 eV below it, so the C2v 108° point is a higher solution.
The C1 triplet chain keeps the Ni 3d everywhere but stays on the 180° solution (7 1 2 3)
through 148° (mixed at 148°, purity 0.54), 0.8 eV above the 6 2 2 3 (3B1-like)
solution the independent runs found at 164°-148°. From 140° it is 6 2 2 3, then 6 3 2 2
at 124°-108°: the lowest triplet points on record. In the chains the singlet and
triplet cross at ~132°.


## (16e,15o) C2v follow chains (`233306`-`233310`, run 2026-11-09)

Five C2v follow chains, 180° -> 108°: `Ras2 = 7 3 2 3`, `Inactive = 17 10 4 10`,
`Iterations = 400 100`. Tags `16e15oF` (singlet, A1, `233306`) and `16e15oT{A1,B1,A2,B2}F`
(triplet, Symmetry 1/2/3/4, `233307`/`233308`/`233309`/`233310`). Each chain passes its
converged CASSCF orbitals to the next point. Archived 2026-11-10 (see "Archive state (2026-11-10)").
Analysis: `py4qiqas/nicl2_c2v_dcheck.py <runs>` ->
`analysis/ANO-RCC-VDZP/C2v/16e15o/nicl2_c2v_dcheck_{runs,orbitals}.csv`. In the same folder,
`nicl2_baseline_scan.py <series runs> -o analysis/ANO-RCC-VDZP/C2v/16e15o` was run once per series
-> `nicl2_16e15o{,TA1,TB1,TA2,TB2}F_baseline_*`. The series comparison
(`analysis/ANO-RCC-VDZP/nicl2_series_comparison.{csv,png}`) has a third panel for these chains,
on the common zero (16e13o C2v singlet at 180°, where the 16e15o singlet sits at −1.25 eV).
`nicl2_triplet_convergence.py --window 16e15o` writes the merged triplet figures
(`nicl2_16e15oT_C2v_{baseline_energies,casscf_convergence,casscf_scan}.png`). The `_casscf_scan` plot
puts all four triplets and the singlet on one axis, zero = the 16e15o singlet at 180°. The per-symmetry
energy and convergence figures of the triplets were removed. The lowest-triplet pick now skips wrong
solutions (Ni d < 5).

**[cluster]** **Status (updated 2026-11-10).** All five chains are complete. S, TA1, TA2 and TB2 have 10/10
points, and TB1 has 8/10 (172° and 156° are missing). At 172° the TB1 CASSCF did not converge in
200 macro-iterations (4 h 13 min, `_RC_NOT_CONVERGED_`, no casSCF.h5), so 164° started from the 180°
orbitals (51 iterations). **156° was lost to us, not to the job.** The 2026-11-10 archive pass
deleted the molcas scratch of `233308` while that point was running. The job was never killed.
Its finalize step then found no scratch ("scratch directory ... does not exist", `Slurm_sbatch.log`),
and the chain went on from the 164° guess. 148°-108° then converged in 13-17 iterations each
(18-29 min a point). **Never delete the scratch of a job still in `squeue`.**

Energies are CASSCF in eV. Zero = 16e15o singlet at 180° (−3127.86572 Eh). Ni d is the Mulliken
Ni d summed over the 15 active orbitals.

| ang | S | TA1 | TA2 | TB1 | TB2 | TB1 − S | 16e13o C2v S | 16e13oTF C1 T |
|---|---|---|---|---|---|---|---|---|
| 180 | 0.00 | 3.90 | 5.84 | 1.07 | 4.25 | +1.07 | 1.25 | 3.36 |
| 164 | 0.11 | 3.70 | 5.55 | 0.76 | 3.96 | +0.65 | 1.36 | 3.20 |
| 148 | 0.42 | 3.45 | 5.05 | 0.58 | 3.46 | +0.16 | 1.67 | 3.04 |
| 140 | 0.65 | 3.35 | 4.78 | 0.53 | 3.22 | −0.13 | 1.89 | 2.19 |
| 132 | 0.93 | 3.30 | 4.56 | 0.52 | 3.03 | −0.41 | 2.17 | 2.19 |
| 124 | 1.25 | 3.31 | 4.42 | 0.57 | 2.90 | −0.68 | 2.48 | 1.93 |
| 116 | 1.61 | 3.38 | 4.36 | 0.68 | 2.86 | −0.92 | 2.84 | 1.93 |
| 108 | 2.02 | 3.54 | 4.41 | 0.87 | 2.93 | −1.15 | 4.57 | 2.03 |
| Ni d | 8.85-8.88 | 1.96-3.01 | 2.07-3.03 | 9.79-9.88 | 2.02-2.03 | | | |

1. **The singlet is a good Ni-3d solution at all 10 points.** Nine active orbitals are >50 % Ni d:
   the five 3d plus four correlating 3d' (3 2 1 2 occupied over a1 b1 a2 b2, all pure irreps).
   The other window orbitals are Ni 3p semicore (a1, b1, b2; occupation 1.99-2.00) and Ni 4p/4f
   virtuals (a1; occupation 0.00). They are inert (8-10 of 15 orbitals have n < 0.02 or n > 1.98).
   So the two extra orbitals bought 3p and 4p/f, not ligand. The
   16e15o singlet runs 1.25 eV below the 16e13o C2v (5 3 2 3) singlet at 180°-116°, with the
   same shape (+1.6 eV from 180° to 116° in both). At 108° the 16e13o C2v point is the known
   higher solution.
2. **TA1, TA2 and TB2 are wrong solutions: the doubly occupied 3d left the window.** Only the two
   singly occupied orbitals are Ni d (Ni d 2.0). Below 148° one Ni-d b2 orbital also enters TA1
   and TA2 (Ni d 3.0). Everything else active is a Cl 3p lone pair (n 1.98-2.00) or its
   Cl-centred partner (n 0.01-0.02), so there is no 3d correlation. The open shells are:
   TA1 a1+a1, TA2 a1+a2, TB2 a1+b2. Their product gives the target symmetry, so the states are
   labelled correctly, but each sits 0.9-3.3 eV above the smaller-space C1 triplet (16e13oTF,
   right-hand column). The guess was already lost at the 180° start, and following the scan kept it
   lost.
3. **TB1 at 180° is the only good triplet** (Ni d 9.88; ten d-like orbitals; open shells
   a1(d 0.71) + b1(d 0.95)). It is 1.07 eV above the singlet. It is also 2.3 eV below the 16e13oTF
   triplet at 180°, which is the 7 1 2 3 solution noted above. Same window, both converged:
   **S-T gap 1.07 eV at 180°, 0.65 eV at 164°** (164°: 3B1 again, Ni d 9.87, open shells
   a1(d 0.73) + b1(d 0.98)).
4. **TB1 is a good 3B1 at all 8 points (analysed 2026-11-10).** Ni d 9.79-9.88, 10 d-like orbitals,
   11 inert, open shells always a1 + b1. With the d split (`nicl2_c2v_dcheck.py`, `d_*` columns),
   the b1 open shell is pure **xz** (d 0.94-0.98). The a1 open shell is pure **x2-y2**, whose Ni
   share grows from 0.71 at 180° to 0.90 at 108° as its σ* ligand tail shrinks. So 3B1 =
   (xz)¹(x2-y2)¹ along the whole path, the same state as the C1 `16e13oTS` chain.
   Towards 108° the wave function becomes more multiconfigurational. The open shells go from
   1.00 to 1.11, and the doubly occupied a2 (xy) and b2 (yz) drop to 1.87.
5. **Singlet/triplet crossing at ~143.5° in (16e,15o) C2v**, by linear interpolation between +0.16 eV
   at 148° and −0.13 eV at 140°. Below that the 3B1 is the ground state, −1.15 eV at 108°. In C1
   (16e,13o) the crossing was at ~135°, so the larger window moves it 8° towards planar. At 108° the
   gap is about the same (−1.24 there). Caveat: in C1 3B2 drops below 3B1 under 140°, and the
   (16e,15o) 3B2 chain here is a wrong solution. Below 140° the TB1 − S column is therefore only an
   upper bound on the lowest-triplet gap. The crossing angle is not affected, because 3B1 is the
   lowest triplet down to 140° in C1.
6. Still open: TA1/TA2/TB2 restarted from orbitals that keep the 3d active (TB1 or singlet orbitals at
   the same angle, with the right Symmetry). 3B2 is the one that matters, below 140°.


### C1 triplet states from the B2 seed (`233993`, analysed 2026-11-10)

`py4qiqas/nicl2_c1_states.py <runs> --zero <16e13oF 180° casSCF.h5>` labels each C1 point
by its open shells: dominant C2v irrep and purity, Ni d share, and which d component.
Output is `analysis/ANO-RCC-VDZP/C1/nicl2_c1_states.csv` (series 16e13oTSB2, TS, TF, T, F).
The zero is the C1 singlet at 180°. Energies are in eV.

| ang | 1A1 (F) | 3B1 (TS) | 3B2 / 3A1 (TSB2) | TF | lowest T − S |
|---|---|---|---|---|---|
| 180 | 0.00 | **1.32** | 1.41 3A1 | 2.10 3A1 (7 1 2 3) | +1.32 |
| 164 | 0.11 | **1.17** | 1.25 3A1 | 1.95 3A1 | +1.06 |
| 156 | 0.24 | **1.07** | 1.15 3A1 | 1.86 3A1 | +0.83 |
| 148 | 0.41 | **0.99** | 1.13 3B2 | 1.79 3A1 | +0.58 |
| 140 | 0.64 | 0.94 | **0.93** 3B2 | 0.94 3B1 | +0.29 |
| 132 | 0.91 | 0.94 | **0.77** 3B2 | 0.94 3B1 | −0.14 |
| 124 | 1.23 | 0.99 | **0.68** 3B2 | 0.68 3B2 | −0.55 |
| 116 | 1.59 | 1.11 | **0.68** 3B2 (mixed) | 0.68 3B2 | −0.91 |
| 108 | 1.99 | 0.75 3B2 (mixed) | **0.75** 3B2 (mixed) | 0.78 3B2 | −1.24 |

1. **3B2 (yz + x2-y2) is stable only from 108° up to 148°.** At 156° the B2-seeded chain moves to
   a 3A1 (z2/x2-y2 holes, distribution 5 3 2 3, Ni d 8.86). That is not the 7 1 2 3 3A1 of
   TF: it is 0.7 eV lower at 180°, and lies 0.08-0.09 eV above 3B1 from 180° to 156°.
2. **The lowest C1 triplet is 3B1 (xz + x2-y2) from 180° to ~140° and 3B2 below that.** 3B1 and 3B2
   cross at 140° (0.94 vs 0.93). Two separate routes reach the same energies: TF matches TSB2 to
   0.00 eV at 124°/116° (3B2), and TS at 140°/132° (3B1). So these are the states' own minima in
   this window, not chain artefacts.
3. **Singlet/triplet crossing at ~135° (C1, 16e,13o)**, by linear interpolation between +0.29 eV
   at 140° and −0.14 eV at 132°. The triplet is 3B2. Below 132° the triplet is the ground state,
   −1.24 eV at 108°.
4. Mixed points: at 116° the TSB2 open shells are only 70 % pure (b2/a1). The energy is the same
   as the pure 3B2 in TF, so the 3B2/3B1 components there are nearly degenerate. At 108° both
   seeded chains have a 4 3 2 4 window with one orbital at 51 % purity, 0.03 eV below the pure
   3B2. Treat 108° as 3B2 ± 0.03 eV.
5. Independent C1 triplets (16e13oT) at 172° and 132°-108° are wrong (Ni d 2.0-4.9), as already noted.
6. Against (16e,15o) C2v: the S-T gap at 180° is 1.07 eV there (TB1 = 3B1) and 1.32 eV here.
   The same state is lowest, and the larger window narrows the gap by 0.25 eV.

### Archive state (2026-11-10)

**[cluster]** `sort_results.sh Implementation_data/NiCl2PH3` filed 52 new runs into
`casscf_and_ci_runs/ANO-RCC-VDZP/`: `16e15oF`, `16e15oTA1F`, `16e15oTA2F`, `16e15oTB2F` (10 each),
`16e15oTB1F` (180°, 164°), all `C2v`, and `16e13oTSB2/C1` (10). The B1-seeded `16e13oTS` folders
were already in the archive. The sorter warns "no RASSCF block in the log wrote
<tag>_no_qicas_casCI" for every chain point except the first (9 of 10 per series), but files
the casCI.h5 anyway. `no_qicas_scf.h5` was copied by hand as before. `run_scripts.log` (plotting
stdout) is not kept, as in earlier archives. The unconverged TB1 172° point (`233308`) is
kept whole in `instructive_fails/`. Every file of the 63 loose folders was checked against the
archive (non-h5 byte for byte, h5 every dataset except the stripped `CI_VECTORS`). The folders
were then deleted, along with the molcas scratch of `233306`-`233310`, `233291`, `233292` and
`233993` (15 GB, which included the TB1 156° partial). `analysis/ANO-RCC-VDZP/C2v/16e15o/` was
regenerated from the archive.

### Archive state (2026-11-10, later)

**[cluster]** TB1 points 148°-108° (`233308`, finished 03:22) were filed by `sort_results.sh` into
`16e15oTB1F/C2v/` (8 points now). `no_qicas_scf.h5` was copied by hand. All files were checked
against the loose folders (non-h5 byte for byte; for h5, every dataset except `CI_VECTORS`). The
loose folders and the job's molcas scratch (1.6 GB) were then deleted. The `Ni15_*_fwd.slurm{out,err}`
files are still loose in the project folder.

## What the (16e,13o) and (16e,15o) spaces hold (2026-11-10)

Composition of the active orbitals (Mulliken, archived casSCF.h5), singlet 180°:
**3 Ni 3p** (n 1.998-1.999, inert) + 4 doubly occupied 3d + the sigma pair (bonding
d 0.37 / Cl 0.32 / P 0.29, n 1.964; sigma* d(x2-y2) d 0.75, n 0.054) + **4 3d'** (n ~0.02).
C1 and C2v (5 3 2 3) are the same solution at 180° (same energy, -3127.819638).
(16e,15o) C2v = the same 13 + **one a1 3p'** (Ni p 0.98, n 0.005) + one a1 orbital with
no Ni or ligand weight (n 0.002). So the 1.25 eV by which (16e,15o) lies below (16e,13o)
is mostly radial correlation of one 3p component (unbalanced semicore correlation),
not valence physics. Triplets: 108° (TS) holds 5 3d + 1 ligand + 4 3d' + 3 3p; 180° (TF)
holds only 2 pure doubly occupied 3d and an inert ligand orbital instead.

Where they come from in the SCF (`py4qiqas/nicl2_c1_rotation.py`,
`analysis/ANO-RCC-VDZP/C1/nicl2_c1_rotation*.csv`): 3p = SCF 27-29 (-89 eV), 3d = 34-37,
ligand/sigma = 41-51, 3d' spread over SCF virtuals 116-126 (+50 to +77 eV). The SCF window
42-54 holds only 16-25 % of the final CASSCF active space. C1 RHF frontier (same at 180°
and 108°): 30-31 Cl 3s, 32-33 and 38-41 P-H bonds, 34-37 Ni 3d, 42-43 P lone pairs,
44-49 Cl 3p (49 = HOMO), 50-66 P-H sigma* / Rydberg with the d(x2-y2) sigma* near 53 and
Ni 4s near 58.

## (24e,18o) C1 baselines (submitted 2026-11-10, `234732` singlet, `234733` triplet)

**[cluster]** Aim: the chemically motivated large space, Ni 3d (5) + 3d' (5) + the 8 ligand donor
orbitals (2 P lone pairs, 6 Cl 3p) with d8 + 16 ligand electrons, large enough that
CASSCF is expensive (singlet ~3.4e8 determinants, 200x the (16e,13o)).
Inputs `make_nicl2_base_inputs.py --nosym [--triplet] --space 24e18o`, families
`24e18o_base_nosym` / `24e18o_trip_nosym`, targets `24e18o` / `24e18oT`. No ALTER, so
**Inactive 37, Ras2 18 = SCF 38-55**: 4 P-H bonds, the 8 lone pairs, 6 low virtuals. The
CASSCF must rotate in the 3d (34-37) and the 3d' (116-126) itself; given the (16e,13o)
history it may well pull in the 3p instead of some lone pairs, or land on a random solution
(see "Triplet and no-symmetry results"). Check the composition before using any point.
Cuts: lower 37|38 1.0-1.9 eV; upper 55|56 only 0.01-0.13 eV at 180°-140° (0.25-0.6 below),
both sides P-H sigma*.
Slurm `prep_dir/QICAS.molcas_joblist_long.slurm`: httc_std, qos httc_mid (5 days, max 15
running per user), 16 cpu, 120 GB. Estimate from the (16e,13o) timing (7.7 min CASSCF,
37 iterations): ~1 day per CASSCF at the same iteration count. A job killed at the wall
time leaves its scratch; finish it with `finalize_calc`.

### Outcome: abandoned, too heavy (2026-11-16)

**The (24e,18o) C1 CASSCF pipeline is not affordable here and was stopped.** The ~1 day/point
estimate above was 4x too optimistic.
- **Only 2 of 20 points finished, both singlets:** 140° (`234732_5`, 3.53 d wall) and 108°
  (`234732_9`, 4.22 d). Each CASCI on SCF orbitals took 5.4-6.5 h. Each CASSCF needed 41 / 51
  macro-iterations at **1.3-2.7 h per iteration** (16 cpu). Both converged on all three
  thresholds: 140° cleanly, 108° with a small ±1e-6 Eh oscillation over iterations 43-47 before it
  settled. E(CASSCF) = −3127.68054487 Eh (140°) and −3127.64133818 Eh (108°). **Their active-space
  composition was never checked**, so the "check before use" warning above still applies. The h5 and
  log files are in `NiCl2PH3_06_ang140_24e18o_base_nosym_234739/` and `…_10_ang108_…_234732/`.
  No `*.chkpfiles/` were kept.
- **[cluster]** **Cancelled 2026-11-16 16:35, before the wall time:** the other 8 singlets (4d18h-4d23h in, all
  still inside the CASSCF and due to hit 4-23:55 within 1-6 h) and all 10 triplets (`234733_0-6`
  running up to 4d19h, `_7-9` never started). The triplets were slower still: their scratch was
  32-48 GB against 15-23 GB for the singlets.
- **[cluster]** **Deleted:** the scratch of all 18 unfinished tasks (~406 GB, including their partly optimised
  orbitals) and their `.slurmout`/`.slurmerr`. Nothing of them is left to restart from. The inputs
  stay in `prep_dir/` (family `24e18o_*_nosym`).
- **What would be needed to retry:** a cheaper route to the same space, e.g. QICAS orbitals into a
  CASCI or a DMRG-SCF with small m, not a plain C1 CASSCF from SCF orbitals. Any >1-day job also
  needs checkpoints that survive the wall time.

### TB1 gap fill (submitted 2026-11-10: `234771` = 172°, `234772` = 156°)

**[cluster]** These fill the two missing points of the 16e15oTB1F chain. Each is a one-point chain
(`QICAS.molcas_follow_chain.slurm`, families `16e15o_TB1_fill172` / `16e15o_TB1_fill156`) seeded
(`SEED=`) with the archived CASSCF of the previous point: 180° for 172°, 164° for 156°.
The inputs are `prep_dir/NiCl2PH3_0{2,4}_ang*_16e15o_TB1_fill.inp`, copies of the `_fwd` inputs with
only the guess path changed. Their h5 tag stays `16e15oTB1F`, so they sort into the same series, and
`nicl2_c2v_dcheck.py` reads `_fill_` runs as series `16e15o_TB1`.
- **[cluster]** **156°:** rerun unchanged. Its first attempt was lost to the deleted scratch, not to the calculation.
- **172°:** gets **`LEVShft = 1.0`** (default 0.5). In `233308` the CASSCF did not converge slowly. It
  locked into a 3-cycle (E = −3127.8279 / −3127.8292 / −3127.8305 Eh, about 0.96 eV on the 16e15o zero)
  from iteration ~30 to 200. The same input from the same orbitals would repeat that cycle.

**[cluster]** **Outcome (2026-11-17): both fills failed in ~1 min and produced nothing.** The home filesystem
was over quota on 2026-11-11 ("Disk quota exceeded" in `Ni15_TB1_fill{172,156}.slurmerr`): the
seed copy into `follow_guess/` and every result copy wrote 0-byte files, molcas never got a guess,
and the chain logged both points FAILED. No scratch is left. **16e15oTB1F is still 8/10**; the
"TB1 chain done" line in the README of 2026-11-10 was premature. Home was at 75 GB on 2026-11-17.
To retry: resubmit the same two inputs (`prep_dir/joblist_16e15o_TB1_fill{172,156}.txt`) after
checking the quota; the 0-byte `follow_guess/16e15o_TB1_fill*.guess.h5` are overwritten by the seed.

## (24e,18o) C1 singlets: sorted and analysed (2026-11-17)

**[cluster]** `234732_5` (140°, run dir `_234739`) and `234732_9` (108°) are filed by `sort_results.sh` into
`casscf_and_ci_runs/ANO-RCC-VDZP/24e18o/C1/` (CI_VECTORS stripped, 0.56 GB each freed),
`no_qicas_scf.h5` copied by hand. Archive checked against the loose folders (non-h5 byte for byte,
h5 every dataset except `CI_VECTORS`). Analysis in `analysis/ANO-RCC-VDZP/C1/24e18o/`:
`nicl2_baseline_scan.py`, `nicl2_c1_states.py --zero <16e13oF 180°>`, `nicl2_c1_rotation.py`.

**Both CASSCFs are wrong solutions: there is no Ni in the active space.**
- Ni d summed over the 18 active orbitals: **0.14 (140°) / 0.13 (108°)** (CASCI on SCF orbitals:
  0.76 / 0.88). Not a single Cl orbital either.
- What is active instead (`mo_character.py`): the 6 P-H bonds (4 at n 1.976, 2 inert), the 2 P
  lone pairs (inert), **4 P 2p core orbitals** (−5.4 Eh, n 2.0000, SCF 20-23), and 6 P-H σ*
  (n 0.022). So 6 orbitals are pinned at 2.0000 and the only correlation is four P-H σ/σ* pairs.
  The CASSCF rotated *away* from the metal: the SCF window kept 46 % of the final space, the rest
  came from the P 2p core and from scattered virtuals 56-101, never from the 3d at 34-37 (w ≤ 0.16).
- Energies: **3.15 eV (140°) and 2.86 eV (108°) above the (16e,13o) C1 singlet chain (16e13oF)** at
  the same angle (3.78 / 4.85 eV on the 16e13oF 180° zero). The CASCI on the same SCF is 0.3 eV
  *below* the (16e,13o) CASCI, so the larger window starts lower and the orbital optimisation
  walks into a P-H local minimum. Converged cleanly, nothing flagged it — findings §20 again.
- Cost recap: CASCI 5.4 / 6.5 h, CASSCF 41 / 51 iterations at 1.9 h each, wall 3.5 / 4.2 d.
- Consequence: these two points are **not baselines** and carry no Ni physics. The 24e18o C1
  family should not be retried from SCF orbitals in any form. A retry needs a guess that
  already holds the Ni 3d + 3d' and the Cl/P donors (e.g. the 16e13oF CASSCF orbitals plus
  ligand lone pairs, or QICAS orbitals), and checkpoints that survive the wall time.

`nicl2_baseline_scan.py` fix (2026-11-17): it read only the first row of each irrep's natural
occupations, and Molcas wraps after 10. Every C1 run with > 10 active orbitals had `occ_casscf`,
`occ_min_strong`, `occ_max_weak` and `n_inert_casscf` cut at 10. The five C1 16e13o series CSVs were
regenerated; only those four columns changed (energies, Ni d, timings unchanged). C2v windows have
≤ 7 per irrep and were not affected.

**[cluster]** Archive state (2026-11-17): after the check above passed, the two loose 24e18o run folders, the two
empty TB1 fill folders and the 0-byte `follow_guess/16e15o_TB1_fill*.guess.h5` were deleted. The
`.slurmout`/`.slurmerr` files stay loose in the project folder.

**[cluster]** **(24e,18o) C1 scan closed (2026-11-17).** The 18 missing points were the long-runners: all were
past 4 days when cancelled on 2026-11-16 (singlets 4d18h-4d23h, triplets up to 4d19h, `234733_7-9`
never started). None reached the 4-23:55 limit. The two that finished are wrong solutions (above),
so the full scan is aborted for good: nothing in `squeue`, no scratch left, and
`prep_dir/joblist_24e18o_{base,trip}_nosym.txt` must not be resubmitted.
