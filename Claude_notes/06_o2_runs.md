# O2 bond-stretch scan

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Second system, started 2026-09-16: QICAS along the O–O distance of O2, singlet
and triplet, 30 geometries each. The point is a small, cheap system with a real
bond-breaking coordinate, where the target only has to be the valence space and
the reference only has to be big enough to recover it at every r.

The earlier O2 runs (`O2_qicas_triplet_218148`, `O2_qicas_triplet_noSym_218130`,
`O2plus_qicas_doublet_218099`) are in `Old_testing/` and predate the workflow
file layout; nothing here builds on them.

Last updated 2026-12-16 (items 20–22 sorted and analysed); before that 2026-12-09 (inventory of `Implementation_data_27Nov2026` and
`_08Dec2026`; item 18, iterscans, qicasorb), merged on 2026-12-11 with the
notes kept on the cluster (last updated there 2026-12-08).

## Scans

A **scan** is one target space at one reference bond dimension m and one DMRG
`conv_thresh`, run over all 30 geometries for both spins. Every scan uses
`ANO-RCC-VTZP`, C1. The reference is (12e,32o) with `Inactive = 2`, except
`scan_12e8o_ref16e32o_m8_tol1e-1`: (16e,32o), `Inactive = 0` (all-electron).

| scan folder | target | m | tol | singlet jobs | triplet jobs | ran |
|---|---|---|---|---|---|---|
| `scan_8e6o_ref12e32o_m16` | (8e,6o) | 16 | 1e-8 | 221839–221932 | 221831–221898 | 2026-09-17, midday |
| `scan_12e8o_ref12e32o_m32` | (12e,8o) | 32 | 1e-8 | 221974–222038 | 221975–222037 | 2026-09-17, evening |
| `scan_12e8o_ref12e32o_m8` | (12e,8o) | 8 | 1e-8 | 222565–222594 | 222554–222613 | 2026-09-24 |
| `scan_12e8o_ref12e32o_m32_tol1e-2` | (12e,8o) | 32 | **1e-2** | 222625–222654 | 222614–222673 | 2026-09-24 evening; sorted 2026-09-29 |
| `scan_12e8o_ref16e32o_m8_tol1e-1` | (12e,8o), **(16e,32o) ref** | 8 | **1e-1** | 241744, 241746–241813 | 241745, 241747–241781 | 2026-11-24; sorted the same day |
| `scan_12e8o_ref12e26o_m8_tol1e-4` | (12e,8o), **(12e,26o) ref**, 5 sweeps max | 8 | 1e-4 | **none on disk** (array `241862`) | 241863–241936 | 2026-11-24 |
| `scan_12e8o_ref12e26o_m8_tol1e-2` | same | 8 | 1e-2 | none | 241945–241974 | 2026-11-24 |
| `scan_12e8o_ref12e26o_m16_tol1e-2` | same | 16 | 1e-2 | 241975–242094 | 241976–242028 | 2026-11-24 |
| `scan_12e8o_ref12e26o_m32_tol1e-2` | same | 32 | 1e-2 | 241977–242101 | 241978–242102 | 2026-11-24 |
| `scan_12e8o_ref12e32o_m16` | (12e,8o) | 16 | 1e-8 | 242225–242479 | 242226–242314 | 2026-11-25 |
| `scan_12e8o_ref12e32o_m8_tol1e-4` | (12e,8o) | 8 | 1e-4 | 242227–242446 | 242228–242500 | 2026-11-25 |
| `scan_12e8o_ref12e32o_m4` | (12e,8o) | **4** | 1e-8 | 242229–242513 | 242230–242514 | 2026-11-25 |
| `scan_12e8o_ref12e32o_m4_tol1e-4` | (12e,8o) | 4 | 1e-4 | 242231–242503 | 242232–242504 | 2026-11-25 |
| `scan_8e6o_ref12e32o_m32` | (8e,6o) | 32 | 1e-8 | 249726, 249728–249765 | 249727, 249742–249791 | 2026-12-08; sorted the same day (item 15). **Since 2026-12-16 also the quintet** (array `5795562`, 5795795–5796162; item 21) |
| `scan_8e6o_ref12e32o_m32_tol1e-6` | (8e,6o), HYBR, 5 sweeps max | 32 | 1e-6 | 254078–254112, 254052 | 254113–254141, 254053 | 2026-12-15; sorted 2026-12-16 (items 20, 22) |
| `scan_8e6o_ref12e32o_m32_tol1e-6_ordnone-none` | same, `&QICAS` without ordering keyword | 32 | 1e-6 | same jobs | same jobs | same |
| `scan_8e6o_ref12e32o_m32_tol1e-6_ordentropy-entropy` | same, `EREOrder` | 32 | 1e-6 | same jobs | same jobs (no 3.25 Å) | same |

The three tol1e-6 scans are **one set of 60 jobs**: each job ran one reference and three `&QICAS` blocks on it, and
the sorter filed each block into the scan of its ordering (Layout, "Several QICAS variants"). Their `dmrg/` pieces are
the same files, hard-linked; the baseline is only in the HYBR scan's `casscf_casci/`.

**Where the scans are.** Every row through `ref12e32o_m4_tol1e-4` is in
`Implementation_data_27Nov2026/O2/`. `Implementation_data_08Dec2026/O2/` holds
| `scan_8e6o_ref12e32o_m32` | (8e,6o) | 32 | 1e-8 | 249726, 249728–249765 | 249727, 249742–249791 | 2026-12-08; sorted the same day (item 15) |
(below), and copies of the m32 (12e,8o) scan and two iterscans. **Renamed:**
`scan_12e8o_ref12e32o_m32` is now
`scan_12e8o_ref12e32o_m32_BESTQICASvsCASSCF_DMRGmuchlower` in both snapshots, and
`iterscan_triplet_12075` is now `iterscan_triplet_12075_BESTQICASvsCASSCF_DMRGmuchlower`
(its analysis folder kept the old name). Six scans have their own
`casscf_casci/`: `scan_8e6o_ref12e32o_m16`, the m32 (12e,8o) scan and the four
| `scan_8e6o_ref12e32o_m32` | (8e,6o) | 32 | 1e-8 | 249726, 249728–249765 | 249727, 249742–249791 | 2026-12-08; sorted the same day (item 15) |
borrow the baseline as described below.
The four 2026-11-25 scans ran as one interleaved set of arrays, so their job
numbers overlap.

Job numbers are not a reliable guide to the scan: the two spins' arrays
interleave, and array `222614` ran the *triplet* template, `222625` the singlet
(the earlier version of this table had them swapped). The scan is read from each
log (below).

The 2026-09-16 arrays `221688`/`221690` had wrong electron counts and overwrote
their baselines (history below); none of their runs is in the archive.

## Layout (2026-09-24)

```
Implementation_data/O2/
  scan_<target>_ref<ref>_m<m>[_tol<t>][_ord<init>-<iter>]/
    qicas/<run>/          .qicas.h5, .<t>_qicas_casCI.h5, .<t>_qicas_casSCF.h5, .log
    dmrg/<run>/           .ref_dmrgCI.h5, .chkpfiles/, .QCMaquis.log, .log
    casscf_casci/<run>/   .<t>_no_qicas_casCI.h5, .<t>_no_qicas_casSCF.h5, .log
    analysis/             the per-scan figures and o2_scan.csv
  analysis/               figures across scans (o2_cas_spaces)
  prep_dir/               templates, geometries, array scripts
```

* **Each run is split by step**, and every piece carries its own copy of the
  log, so any piece can be read alone. The per-run `Analysis_plots_*/` folder
  written by the job is split the same way by file name.
* **One baseline per target space.** The plain CASCI/CASSCF do not depend on m or
  on the DMRG threshold, only on space, spin and geometry. `scan_12e8o_ref12e32o_m8` and
  `scan_12e8o_ref12e32o_m32_tol1e-2` have no `casscf_casci/`: their baselines matched the
  `scan_12e8o_ref12e32o_m32` ones to < 1e-7 Eh at all 60 points and were dropped; their
  logs still hold the energies. The analysis
  borrows the baseline of the same spin and geometry from another scan of the
  same space.
* **`_ref<ne>e<no>o` names the DMRG reference space** (its active space), always,
  since 2026-11-24: the folders were renamed then (`scan_12e8o_m32` →
  `scan_12e8o_ref12e32o_m32`, …), after the (16e,32o) scan had been filed under a
  name indistinguishable from a (12e,32o) one. The sorter reads it from the DMRG
  block of the log. Figure labels leave out the usual (12e,32o).
* The `_tol<t>` suffix appears only when `conv_thresh` is not 1e-8.
* The `_ord<init>-<iter>` suffix (2026-12-15) is the QICAS orbital ordering, `INITord`-`ITMOde` in lower
  case, read from the `&QICAS` echo in the log (`Initial ordering (INITord) : …`). It appears only when the
  ordering is not the default HYBR/HYBR (e.g. `_ordnone-entropy` for `INITord NONE` + `ITMOde ENTROPY`);
  a log without the echo counts as HYBR/HYBR. Without it the sorter would merge scans that differ only in ordering.
* **Several QICAS variants in one run (2026-12-16).** A job that runs `&QICAS` more than once on one reference
  writes `.qicas_<TAG>.h5` and `.<t>_qicas_<TAG>_cas{CI,SCF}.h5` per block (TAG = HYBR, NONE, ENTR in `254052`/`254053`).
  `o2_sort_runs.py` files each variant into the scan of its own ordering (read from that block's `&QICAS` echo):
  its QICAS files keep their tagged names in that scan's `qicas/`, and the log, `dmrg/` and baseline are hard-linked
  into every scan of the run. The job's bare `.qicas.h5` (the last block's file copied again) is checked
  byte-identical and dropped. `o2_layout.view` shows each variant under the standard names, with a log cut down
  to that one block (`variant_log`), so every reader sees an ordinary one-QICAS run; the archived log stays whole.
  A variant the job never reached is not filed (triplet 3.25 Å has no ENTR).
* This is **not** the CopperOx archive (`reference_runs/`, `qicas_runs/`,
  `casscf_and_ci_runs/`, `05_tooling.md`): O2 has one basis and one symmetry, and
  the scan is the unit every O2 figure is drawn for.

**[cluster]** **New runs land flat in `O2/`** (`run_calc_slurm` writes
`O2/<template>_<tag>_<jobid>/`). Sort them with `py4qiqas/o2_sort_runs.py`: it
does a dry run unless you pass `--apply`, reads the scan from each log, and
skips a run whose log is not closed yet. Then re-run the analysis
([`05_tooling.md`](05_tooling.md), O2 section).

## Geometries

**[cluster]** `prep_dir/geom_trajectories/O2_<r·10⁴>.xyz`, O at the origin, second O on z;
`O2_12075` = 1.2075 Å. `sampling.md` there asks for ~55 points; the scan uses
30, keeping its regions with a coarser step:

| index | region | r (Å) |
|---|---|---|
| 0–1 | repulsive wall | 0.90 0.95 |
| 2–13 | equilibrium / FC | 1.00–1.50 by 0.05, plus 1.2075 |
| 14–18 | crossing / Herzberg–B | 1.60 1.70 1.80 1.90 2.00 |
| 19–23 | intermediate | 2.20 2.40 2.60 2.80 3.00 |
| 24–29 | long range | 3.25 3.50 3.75 4.00 4.50 5.00 |

**[cluster]** The array index maps to these in order; the table is also in the slurm header.

## Inputs and submission

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

**[cluster]** `prep_dir/O2_qicas_singlet.inp` and `O2_qicas_triplet.inp` are the templates,
identical except `Spin`. They carry a placeholder, not a geometry:

```
>> COPY …/prep_dir/geom_trajectories/O2_XXXXX.xyz $CurrDir/O2_current.xyz
```

**[cluster]** Each array task `sed`s `O2_XXXXX` → `O2_<tag>` into
`prep_dir/<template>_<tag>.inp` and hands that to `run_calc_slurm`; it aborts,
writing to `O2/Slurm_sbatch.log`, if the xyz file or the placeholder is missing.
`QICAS.molcas_O2geom_array.slurm` defaults to the singlet template,
`QICAS.molcas_O2_Tgeom_array.slurm` to the triplet, and
`QICAS.molcas_O2geom_array_HM.slurm` is the `httc_high_mem` variant; `QICAS.molcas_O2_Tgeom_array_serial.slurm` (2026-11-24) is the triplet script on the
`serial` cluster (`serial_std`, 20 GB, no QOS), for when `httc` is full (first use did not start: see the 1e-2 scan below); another
template goes in with `sbatch --export=ALL,INP_TPL=<name> …`. Jobs run on the
**`httc` cluster**: `squeue` without `--clusters=httc` (or `all`) shows nothing.
Slurm output goes to `O2/O2_geom_qicas_%A_%a.slurm{out,err}`.

**[cluster]** **The templates are edited in place between scans**, so `prep_dir/` only shows
the latest scan's settings. What a finished run actually ran is in its log.

Workflow of the current templates ((12e,8o) target):

| step | space | written to |
|---|---|---|
| RASSCF CIONLY on SCF orbitals | `Inactive = 2`, `Nactel = 12`, `Ras2 = 8` | `.12e8o_no_qicas_casCI.h5` |
| RASSCF on SCF orbitals | same | `.12e8o_no_qicas_casSCF.h5` |
| DMRG-CI reference, 2-RDM | `Inactive = 2`, `Nactel = 12`, `Ras2 = 32` | `.ref_dmrgCI.h5` |
| QICAS (`HYBR`) | `INAC = 2`, `ACTO = 8` | `.qicas.h5` |
| RASSCF CIONLY on QICAS orbitals | inherited | `.12e8o_qicas_casCI.h5` |
| RASSCF on QICAS orbitals | inherited | `.12e8o_qicas_casSCF.h5` |

The (8e,6o) scan used `Inactive = 4`, `Nactel = 8`, `Ras2 = 6` and
`INAC = 4`, `ACTO = 6`, same reference. O2 has 16 electrons; `ANO-RCC-VTZP` gives
60 MOs in C1. (12e,8o) contains (8e,6o): active orbitals 3–10 against 5–10.

### History: the 2026-09-16 inputs (fixed 2026-09-17)

**[cluster]** The first arrays (`221688`, `221690`) ran the baseline CASCI as O2⁴⁺
(`Inactive = 2` + `Nactel = 8`) and the DMRG reference as O2²⁺ (`Inactive = 2` +
`Nactel = 10`), copied the baselines to the names the QICAS steps later
overwrote, and sent all 60 tasks' output to one `~/O2_geom_qicas.slurmout`. All
four were fixed before `scan_8e6o_ref12e32o_m16`: every CAS is now `Inactive*2 + Nactel =
16`, the baselines are `.<t>_no_qicas_*`, and output is per task (`%A_%a`).
`o2_scan.py` still checks every step's charge and prints any non-neutral one.

## What the scans show (as of 2026-09-29)

Numbers live in `scan_*/analysis/o2_scan.csv` and
`analysis/o2_cas_spaces.csv`; what follows is what they mean.

1. **With a good enough reference, QICAS recovers the CASSCF.** The CASSCF on
   QICAS orbitals equals the baseline CASSCF to within ~1 meV almost everywhere
   in the two m ≥ 16 scans, and where it differs it is lower. The one sizeable
   case, triplet 2.2 Å in (12e,8o), is the baseline CASSCF landing in a worse
   solution (−53 meV), not QICAS.
2. **The CASCI on QICAS orbitals is the sensitive quantity, and it tracks the
   reference.** At m = 32 it sits a steady ~0.19–0.24 eV above the CASSCF along
   the whole curve and the singlet–triplet gap it gives is smooth. At (8e,6o)
   m = 16 it is noisy (singlet 2.0 and 3.25 Å, jumps of up to 0.25 eV in the S–T
   gap). At m = 8 it is 0.2–0.9 eV above the CASSCF beyond 2 Å.
3. **Triplet 1.60 Å is a hard point for QICAS**: the QICAS CASCI is ~9 eV off at
   both (8e,6o) m = 16 and (12e,8o) m = 8, and fine at m = 32. The plots treat it
   as an off-scale spike.
4. **m = 8 breaks the orbital optimisation too.** Its DMRG references stop after a
   median ~20 sweeps (m = 32: ~60; one m = 8 triplet stopped after 2). The
   triplet CASSCF on QICAS orbitals lands 1.1–1.3 eV above the baseline at
   1.15 and 1.2075 Å, 0.36 eV at 0.95 Å, and fails to converge at 0.95 Å
   (`222556`, `_RC_NOT_CONVERGED_`; kept in the archive, left out of the plots).
5. **Enlarging the target from (8e,6o) to (12e,8o) buys ~0.12 eV (singlet) and
   ~0.16 eV (triplet) at the CASSCF level around 1.2–1.5 Å**, falling to zero by
   ~2.5 Å: the two extra orbitals matter only near equilibrium.
6. **Variational violation, small:** the (12e,8o) CASSCF sits 2–7 meV *above*
   the (8e,6o) one at singlet 4.0, 4.5, 5.0 Å and triplet 3.5 Å. It contains the
   smaller space, so this is the (12e,8o) CASSCF settling in a slightly higher
   minimum at long range. Independent of m (the baseline is shared).
7. Spectroscopic shape at (12e,8o), CASSCF from HF orbitals: r_e ≈ 1.25 Å
   (singlet) and 1.21 Å (triplet); the S–T gap crosses zero near 1.9 Å and dips
   to about −0.1 eV at 2.0–2.2 Å before vanishing. The QICAS CASCI at m = 32
   gives the same shape.

8. **A loose DMRG threshold (`conv_thresh = 1e-2`) at m = 32 is enough for the
   CASSCF, not for the triplet CASCI** (`scan_12e8o_ref12e32o_m32_tol1e-2` against
   `scan_12e8o_ref12e32o_m32`).
   * The reference stops after a median **3 sweeps** (1e-8: ~56) and lands
     0.04–1.6 eV higher (median +0.35 eV). A run takes a median 4.5 min against
     15.6 min, 4.7 h for the whole scan against 18.1 h: **~4× cheaper**.
   * CASSCF on QICAS orbitals: identical to 1e-8 within 1 meV almost everywhere.
     Where it differs it is *lower* — singlet 2.4 Å −15 meV, triplet 2.4 Å
     −24 meV, triplet 4.0 Å −4.5 meV — i.e. the baseline CASSCF (and the 1e-8
     QICAS one) sit in a slightly higher minimum there, the same kind of case as
     triplet 2.2 Å (item 1).
   * CASCI on QICAS orbitals, singlet: within ±35 meV of 1e-8 (+73 meV at 1.0 Å),
     often slightly lower beyond 2 Å. CASCI−CASSCF gap median 0.17 eV (1e-8: 0.15).
   * CASCI on QICAS orbitals, triplet: 0.1–0.3 eV worse at 0.95–1.3 Å and at
     2.2–2.8 Å and 3.25 Å; gap median 0.29 eV, max 0.59 (1e-8: 0.19, 0.25). The
     S–T gap it gives is bumpy at 1.35 and 3.25 Å. Quality between m = 32 and
     m = 8.
   * Nothing breaks the way m = 8 did: no lost CASSCF solution, triplet 1.60 Å
     fine. One QICAS minimiser hit its 1000-step cap (triplet 0.95 Å, `222616`);
     its CASSCF is still fine.
   * FQI is lower at 1e-2 at every point — which, per the Cu2O2 rule, says
     nothing about quality.

9. **`scan_12e8o_ref16e32o_m8_tol1e-1` (2026-11-24) changed two things at once, not one: m = 8 with
   `conv_thresh = 1e-1`, AND an all-electron (16e,32o) reference (`Inactive = 0`, O 1s
   in the DMRG) instead of the (12e,32o) `Inactive = 2` of every earlier scan.** Since
   2026-11-24 the folder names carry the reference, so this one is `ref16e32o`. So the
   comparison with `scan_12e8o_ref12e32o_m8` below does not isolate the threshold, and the
   reference energies of the two cannot be compared at all.
   * Every DMRG reference stops after **1 sweep** (m = 8 at 1e-8, (12e,32o): median 20).
   * The cost is the same as m = 8 at 1e-8: median 4.4 min a run, 4.3 h for the scan
     (against 4.1 min, 5.8 h). At m = 8 the SCF, the baselines and the QICAS step cost
     as much as the DMRG.
   * CASSCF on QICAS orbitals: the baseline at every point except **singlet 0.90 Å
     (+0.43 eV)** and **triplet 1.00–1.2075 Å (+0.74 to +1.33 eV)**. m = 8 at 1e-8
     lost only 0.95, 1.15 and 1.2075 Å.
   * CASCI on QICAS orbitals − CASSCF: median 0.47 eV singlet and 0.68 eV triplet,
     against 0.18 / 0.28 (m = 8 at 1e-8) and 0.15 / 0.19 (m = 32). The worst points
     are singlet 1.00 and 1.10 Å (~1.1 eV) and triplet 0.95–1.10 Å (1.3–2.3 eV).
     **Triplet 1.50 Å is an 11 eV spike.** 1.60 Å, the hard point in item 3, is fine
     here. Beyond 2 Å the CASCI sits 0.4–0.8 eV above the CASSCF.
   * The QICAS minimiser converged at all 60 points (53–915 steps). FQI 0.02–0.13.
   * All 60 baselines matched `scan_12e8o_ref12e32o_m32` to 1e-7 Eh and were dropped (the
     baselines do not involve the reference).

10. **[cluster]** **`scan_12e8o_ref12e26o_m8_tol1e-4`, triplet only (sorted 2026-11-24 16:40). The singlet
    array `241862` was cancelled before any task started, so this scan stays triplet-only.** Its
    scratch (2.2 GB) and slurm output were deleted after the logs were byte-checked. Each run takes 1.5–2.6 min. The DMRG reference stops after 1–4 sweeps, below the
    cap of 5. Against `scan_12e8o_ref12e32o_m8` (m = 8, 1e-8, (12e,32o)):
    * CASSCF on QICAS orbitals: the baseline except at 1.00, 1.05 and 1.15 Å (+0.74, +0.86,
      +1.15 eV). m = 8 at 1e-8 also lost three points (0.95, 1.15, 1.2075 Å), but a different set.
      The QICAS minimiser hit the 1000-step cap at 1.10 Å (`241912`); its CASSCF is still fine.
    * CASCI on QICAS orbitals − CASSCF: median 0.71 eV, against 0.28 (m = 8, 1e-8) and 0.19
      (m = 32). The worst stretch is 0.90–1.2075 Å, at 1.1–2.0 eV. Beyond 1.8 Å it is a flat
      0.62–0.88 eV, about 0.3 eV worse than m = 8 at 1e-8.
    * No spike: the maximum is 2.0 eV (m = 8 at 1e-8: 8.8 eV at 1.60 Å; (16e,32o) 1e-1: 11 eV
      at 1.50 Å).
    * Overall quality is that of the (16e,32o) 1e-1 scan (median 0.68 eV), at a third of its cost.
      Three things changed at once (reference size, threshold, sweep cap), so this does not say
      which one costs the accuracy.

**[cluster]** **Submitted 2026-11-24, split three ways: tasks 0–9 on `httc_std` (`241960`), 10–14 on `httc_std` (`241970`; first on `httc_high_mem` as `241939`, never started, cancelled), 15–29 on `httc_std` (`241945`, QOS `httc_light`).** Tasks 0–9 went to the `serial` cluster first (`5752193`), sat 25 min unstarted with nothing ahead of it (QOS `cm4_serial`, `cpu=192` cap, probably full) and were cancelled and moved back. Settings: triplet only, same as item 10 but `conv_thresh = 1e-2`
((12e,26o) reference, m = 8, `nsweeps = 5`). It will be filed as `scan_12e8o_ref12e26o_m8_tol1e-2`.
Against item 10 only the threshold changes. The singlet template is still at 1e-4.

11. **`scan_12e8o_ref12e26o_m8_tol1e-2`, triplet only (sorted 2026-11-24 evening): at m = 8 on
    (12e,26o), 1e-2 and 1e-4 give the same answer wherever the two DMRG runs stop at the same
    sweep. Where 1e-4 sweeps on, 1e-2 is worse.** Only the threshold differs from item 10.
    * Sweeps 1–4, median 1 (1e-4: median 2). At 24 of 30 geometries the reference energy equals
      the 1e-4 one to < 0.012 eV, and so do the CASSCF and the CASCI on QICAS orbitals (within
      0.02 eV beyond 1.8 Å).
    * At the other six (0.95, 1.00, 1.10, 1.30, 1.35, 1.50 Å), 1e-2 stops one sweep earlier and the
      reference sits 0.12–2.0 eV higher. The CASCI on QICAS orbitals is then up to 1.8 eV worse
      (1.00 Å: 2.12 against 0.36 eV), and **triplet 1.50 Å is a 10.8 eV spike again**: the same point
      as the (16e,32o) 1e-1 scan (item 9), absent at 1e-4.
    * CASSCF on QICAS orbitals: lost at 1.05, 1.10 and 1.15 Å (+0.86, +1.00, +1.15 eV); 1e-4 lost
      1.00, 1.05 and 1.15 Å instead. Two QICAS runs hit the 1000-step cap (1.25 Å `241969`, 1.50 Å
      `241974`).
    * CASCI on QICAS orbitals − CASSCF: median 0.74 eV (1e-4: 0.71; m = 8 1e-8 (12e,32o): 0.28;
      m = 32: 0.19).
    * **[cluster]** No time saved: median 2.2 min a run against 1.4 min at 1e-4. It ran on `httc_std` rather
      than `httc_high_mem`, so the difference is the node, not the threshold.
    * **[cluster]** Ran as `241945` (15–29), `241960` (0–9) and `241970` (10–14), all on `httc_std`. The scratch
      (2.1 GB) and slurm output were deleted after the logs were byte-checked.
    * `o2_cas_spaces.py` was not rerun: with two triplet-only scans it would keep only the triplet
      and drop every singlet from the cross-scan figure.

**[cluster]** **Ran 2026-11-24 18:05–21:10, all on `httc_std` (results: item 12):** singlet and triplet at **m = 16 and m = 32**, same
`conv_thresh = 1e-2`, (12e,26o) reference and `nsweeps = 5` as item 11. Arrays: singlet m16 `241975`, triplet
m16 `241976`, singlet m32 `241977`, triplet m32 `241978`. They will be filed as
`scan_12e8o_ref12e26o_m16_tol1e-2` and `…_m32_tol1e-2`.

**[cluster]** **Two scans side by side need their own templates and job names.** Each task `sed`s its template only
when it starts, and `run_calc_slurm` copies all of `prep_dir/` into scratch. So one template edited
between scans would change the pending tasks of the first scan, and two runs of one geometry would
write the same `prep_dir/<job>.inp`. The templates are therefore `O2_qicas_<spin>_m16.inp` /
`_m32.inp`, submitted with `--export=ALL,INP_TPL=O2_qicas_<spin>_m16`. Runs are named
`O2_qicas_<spin>_m16_<geom>_<jobid>`. `o2_layout.RUN` (and `o2_plots`) accept that optional
label, which must start with a letter, since 2026-11-24. The scan is still read from the log; the
label only keeps names apart.

12. **m = 8 → 16 → 32 on the (12e,26o) reference, `conv_thresh = 1e-2`, `nsweeps = 5`
    (`scan_12e8o_ref12e26o_m{16,32}_tol1e-2`, both spins; m = 8 triplet only, item 11): more m
    helps near equilibrium, but even m = 32 on (12e,26o) is about twice as far off as m = 32 on
    (12e,32o) at the same threshold. Beyond ~3 Å m = 16 and m = 32 agree, so there the six dropped
    virtuals, not m, set the error.**

    CASCI on QICAS orbitals − CASSCF, eV (median / 90th percentile / max):

    | reference, m, tol | singlet | triplet | CASSCF lost (> 0.1 eV) | median min/run |
    |---|---|---|---|---|
    | (12e,26o), m 8, 1e-2 | — | 0.74 / 1.99 / 10.8 | T 1.05, 1.10, 1.15 | 2.2 |
    | (12e,26o), m 16, 1e-2 | 0.49 / 0.80 / 1.0 | 0.66 / 1.13 / 2.6 | T 1.20 | 2.5–2.6 |
    | (12e,26o), m 32, 1e-2 | 0.37 / 0.70 / 0.80 | 0.43 / 0.75 / 1.06 | none | 3.1–3.2 |
    | (12e,32o), m 32, 1e-2 | 0.17 / 0.22 / 0.23 | 0.29 / 0.46 / 0.59 | none | 4.0–5.2 |
    | (12e,32o), m 32, 1e-8 | 0.15 / 0.23 / 0.24 | 0.19 / 0.22 / 0.25 | none | 15–16 |

    * The 5-sweep cap hardly matters at 1e-2: the DMRG stops after a median 1–2 sweeps (26o) and 3
      sweeps (32o, uncapped) anyway.
    * Singlet: (12e,26o) m = 32 matches (12e,32o) only around equilibrium (0.18 against 0.05 eV at
      1.1–1.6 Å). From 3.0 Å on it is a flat 0.47–0.71 eV, identical to m = 16 at the same points, against
      0.18–0.23 for (12e,32o). The triplet behaves the same way: 0.48–0.79 eV beyond 2.2 Å at both m.
    * m = 32 on (12e,26o) has no lost CASSCF solution and no CASCI spike: the 10.8 eV point at
      triplet 1.50 Å (m = 8) is 0.35 eV here. m = 16 still loses triplet 1.20 Å (+1.30 eV) and has a
      2.6 eV CASCI point at triplet 1.10 Å.
    * The QICAS minimiser hit its 1000-step cap twice in each triplet scan (m 16: 1.00, 1.05 Å;
      m 32: 0.90, 0.95 Å), never in the singlet ones.
    * Saving from 32 to 26 orbitals at m = 32, 1e-2: ~4.6 → ~3.2 min a run. That is not worth the
      error doubling.
    * **[cluster]** Scratch (9.2 GB) and the 240 slurm files were deleted after all 120 logs were byte-checked.
      `o2_cas_spaces.py` was not rerun: there are now 9 (space, m, tol, ref) groups, more than its
      8 colours, and two triplet-only scans would drop every singlet from the figure.

**Open:** where between 1e-2 and 1e-8 the triplet CASCI on QICAS orbitals
recovers m = 32 quality; 1e-4 or 1e-5 is the obvious next scan.

**[cluster]** **Ran 2026-11-25 13:07–16:35, all on `httc_std` (`QICAS.molcas_O2geom_array.slurm`, both spins), 240/240 "Happy landing", sorted and analysed the same day (results: items 13–14):**
four scans that repeat `scan_12e8o_ref12e32o_m8` exactly ((12e,32o) reference, `Inactive = 2`,
`nsweeps = 100000`, triplet final RASSCF with `QUNE`) and change only m and `conv_thresh`. Templates
`prep_dir/O2_qicas_<spin>_<label>.inp`, written from the `_m16` (12e,26o) templates with Ras2/SOCC/DMRG
settings put back to the (12e,32o) values; the input echo was diffed against the old m8 log.

| label | m | tol | singlet | triplet | will be filed as |
|---|---|---|---|---|---|
| `r32m16` | 16 | 1e-8 | 242225 | 242226 | `scan_12e8o_ref12e32o_m16` |
| `r32m8t4` | 8 | 1e-4 | 242227 | 242228 | `scan_12e8o_ref12e32o_m8_tol1e-4` |
| `r32m4` | 4 | 1e-8 | 242229 | 242230 | `scan_12e8o_ref12e32o_m4` |
| `r32m4t4` | 4 | 1e-4 | 242231 | 242232 | `scan_12e8o_ref12e32o_m4_tol1e-4` |

13. **`scan_12e8o_ref12e32o_m16` (triplet sorted 2026-11-25 15:20, singlet 16:15; 60/60 "Happy landing"). Singlet: median 0.197 eV, max 0.52 eV (2.00 Å), no lost CASSCF.
    on the (12e,32o) reference at `conv_thresh = 1e-8`, m = 16 already matches m = 32 everywhere except
    triplet 1.60 Å, which is the item-3 failure again (9.0 eV; m = 8: 8.8 eV).** At 1.60 Å the QICAS
    CASCI occupations show one orbital at ~0.01 and three at ~1.0. The window QICAS picks is wrong, but
    CASSCF from it recovers the baseline exactly. Of the three m values, only m = 32 gets this point right.

    Triplet CASCI on QICAS orbitals − CASSCF, eV (median / 90th percentile / max, 30 points):

    | m | median | p90 | max |
    |---|---|---|---|
    | 8 | 0.278 | 1.345 | 8.76 (1.60 Å) |
    | 16 | 0.190 | 0.228 | 8.95 (1.60 Å) |
    | 32 | 0.190 | 0.212 | 0.234 |

    * The m = 8 spikes at 0.95/1.05/1.15/1.2075 Å (0.8–1.6 eV) are gone at m = 16.
    * QICAS CASSCF = baseline CASSCF at every point; the baseline energies equal m = 32's to < 1e-7 meV.
    * QICAS not converged at 0.90 Å (also flagged at m = 8, 0.95 Å). DMRG-CI energy sits 1.0–2.8 eV
      above m = 32 (m = 8: 2.0–4.1 eV).
    * **It kept its own `casscf_casci/` baselines**, because the m = 32 scan, which holds the only (12e,8o)
      baselines, was renamed to `scan_12e8o_ref12e32o_m32_BESTQICASvsCASSCF_DMRGmuchlower`. That name
      does not match `o2_layout.SCAN`, so `scans()` and `baseline_dir()` no longer see the folder. Scans
      that borrow its baselines (`…_m8`, `…_m32_tol1e-2`, the (12e,26o) ones) will lose them when
      re-analysed, and `o2_cas_spaces.py` leaves it out.

14. **m and `conv_thresh` on the (12e,32o) reference (`scan_12e8o_ref12e32o_{m16, m8_tol1e-4, m4, m4_tol1e-4}`,
    sorted 2026-11-25 16:15–16:40): quality goes m32 ≈ m16 > m8 > m8/1e-4 > m4 > m4/1e-4. Below m = 16
    the CASCI on QICAS orbitals is systematically worse, not only at isolated geometries. At m = 4 the
    triplet 1.50 Å spike reappears (11.0 eV at both thresholds), and the CASSCF from QICAS orbitals
    loses the baseline solution.**

    CASCI on QICAS orbitals − baseline CASSCF, eV, median / p90 / max (30 points per spin):

    | scan | singlet | triplet | QICAS-CASSCF lost (> 0.1 eV) S / T |
    |---|---|---|---|
    | m32, 1e-8 | 0.152 / 0.234 / 0.24 | 0.190 / 0.212 / 0.23 | 0 / 0 |
    | m16, 1e-8 | 0.197 / 0.225 / 0.52 | 0.190 / 0.228 / 8.95 (1.60 Å) | 0 / 0 |
    | m8, 1e-8 | 0.180 / 0.464 / 0.63 | 0.278 / 1.345 / 8.76 (1.60 Å) | 0 / 1 |
    | m8, 1e-4 | 0.196 / 0.486 / 0.70 | 0.482 / 1.454 / 1.62 | 0 / 3 (1.00, 1.15, 1.2075) |
    | m4, 1e-8 | 0.562 / 0.808 / 1.18 | 0.801 / 1.896 / 10.98 (1.50 Å) | 2 / 3 (1.10–1.25) |
    | m4, 1e-4 | 0.633 / 1.173 / 1.32 | 0.896 / 2.237 / 11.01 (1.50 Å) | 2 / 5 (0.90–1.15) |

    * The threshold costs more at m = 8 than at m = 4. 1e-8 → 1e-4 nearly doubles the triplet median at
      m = 8 (0.28 → 0.48 eV) but only adds 0.1 eV at m = 4, where m already dominates. At m = 8 the 1e-4 scan
      trades the 1.60 Å spike for a uniformly bad 0.9–1.2 Å region (0.9–1.6 eV at every point).
    * At m = 4 the dissociation limit is off too: a flat 0.6 eV (singlet) and 0.7–0.8 eV (triplet) from
      3 Å on, against 0.2 eV at m ≥ 16. With a reference that poor, QICAS picks a worse window everywhere.
    * Triplet 1.60 Å fails at m = 8 and m = 16 but not at m = 4 or m = 8/1e-4. Triplet 1.50 Å fails at m = 4
      (both thresholds), as in the (16e,32o) 1e-1 and (12e,26o) m8 scans. Both are the same kind of
      failure: a window with an empty orbital and singly occupied ones. They are not monotonic in m.
    * DMRG-CI energy above m = 32: m16 1.0–2.8, m8 2.0–4.1, m4 2.6–5.5 eV. tol 1e-4 vs 1e-8 changes it by
      < 0.4 eV at a given m.
    * QICAS not converged: m16 T 0.90; m8/1e-4 T 0.95, 1.00, 1.10; m4 T 1.15, 1.25, 1.35, 1.50; m4/1e-4 T
      1.15, 1.2075. Orbital-optimization warnings in the QICAS CASSCF at 4.5–5 Å for both m = 4 scans.
    * All four scans kept their own baselines (renamed m32 folder, item 13). They equal the m = 32 ones.
    * `o2_cas_spaces.py` was not rerun: it cannot see the renamed m32 scan.

**[cluster]** **Submitted 2026-12-08: `scan_8e6o_ref12e32o_m16` at m = 32** (singlet array `249726`, triplet `249727`;
first submitted as `249671`/`249672` with the script defaults, cancelled before starting), 8 CPUs, 20 GB,
5:55 limit; moved while pending to `httc_high_mem` / QOS `httc_light_hm` (singlet tasks 0–1 had just started on
`httc_std` / `httc_testing` and stayed there; `httc_std` was full),
`QICAS.molcas_O2geom_array.slurm`, 30 geometries each). Templates
`prep_dir/O2_qicas_<spin>_act8r32m32.inp` are the input echo of the m16 scan's 1.2075 Å logs with only
`max_bond_dimension` 16 → 32: (8e,6o) target (`Inactive = 4`, `INAC = 4`, `ACTO = 6`), (12e,32o) reference,
`conv_thresh = 1e-8`, `nsweeps = 100000`, and **no `QUNE`** in the triplet final RASSCF, as in the m16 scan
(the later (12e,8o) templates have it). Runs are named `O2_qicas_<spin>_act8r32m32_<geom>_<jobid>`, to be filed as
`scan_8e6o_ref12e32o_m32`. Its baselines repeat the m16 scan's (8e,6o) ones.

15. **`scan_8e6o_ref12e32o_m32` (sorted and analysed 2026-12-08; 60/60 "Happy landing"): m = 32 removes
    the (8e,6o) m = 16 triplet 1.60 Å spike and tightens the tail. The median does not move.**
    The sorter dropped all 60 baselines, because they equal the m16 scan's. The analysis borrows them from
    `scan_8e6o_ref12e32o_m16`.

    CASCI on QICAS orbitals − baseline CASSCF, eV, median / p90 / max (30 points per spin):

    | scan | singlet | triplet |
    |---|---|---|
    | (8e,6o) m16 | 0.211 / 0.263 / 0.51 (2.00 Å) | 0.195 / 0.268 / 9.00 (1.60 Å) |
    | (8e,6o) m32 | 0.199 / 0.236 / 0.31 (0.90 Å) | 0.196 / 0.234 / 0.60 (0.90 Å) |

    * Triplet 1.60 Å: 9.0 → 0.11 eV, as with (12e,8o) at m = 32 (item 3). The singlet noise at m = 16
      (2.0 Å, 3.25 Å) is gone; the singlet values move by < 0.14 eV elsewhere. The one point that got worse is
      triplet 0.90 Å (+0.38 eV, now 0.60 eV), the worst of either spin.
    * QICAS converged at every point (m16: not at triplet 0.90 Å). Median 225 QICAS steps (m16: 181).
    * DMRG-CI reference 0.9–2.8 eV below m = 16 (median 1.5 eV).
    * **The singlet QICAS-CASSCF lands on a different solution from the baseline at 0.90–1.60 Å and at 2.4 Å.**
      `o2_scan.py` flags 1.40, 1.50 and 1.60 Å as `lost_base` because the QICAS CASSCF is 55–68 meV
      *below* the HF-started baseline there. The QICAS solution has the π*² closed-shell shape: natural
      occupations 1.96–1.62 with a partner at 0.05–0.39, plus two orbitals at ≈ 1.99. The baseline is the
      open-shell pair (two at 1.0–1.2). Elsewhere in 0.9–1.35 Å the QICAS one is up to 13 meV *above*.
      At m = 16 the QICAS CASSCF matched the baseline everywhere (|Δ| ≤ 7 meV). No triplet point is affected.
      So the baseline is not the lowest (8e,6o) singlet CASSCF at 1.4–1.6 Å. This is the same kind of case as
      item 1's triplet 2.2 Å.
    * QICAS route (DMRG + QICAS + 2 RASSCF) wall time: median 16 min, max 65 min (m16: 9.7 / 41).
    * **[cluster]** `o2_cas_spaces.py` was not rerun (items 13–14). `o2_window_gaps.py` was not run, and now cannot be:
      the scratch (49 GB, 60 folders) was deleted on 2026-12-08, after all 120 archived logs were byte-checked
      against it. The slurm files had been deleted before that.

16. **[cluster]** **Mutual information after QICAS for `scan_8e6o_ref12e32o_m32`, triplet 1.2075 Å (started 2026-12-08).**
    This repeats the (12e,8o) m32 point (`qicasorb_dmrgCI_m32`, job 249739_37). "Before" is the scan's reference MPS,
    measured into `analysis/mutinf/O2_qicas_triplet_act8r32m32_12075_249769.before.h5` (Σs1 = 1.737, ΣI = 0.661).
    "After" is a (12e,32o) DMRG-CI on the QICAS orbitals, in `O2/qicasorb_dmrgCI_m32_8e6o/`, job 249842_37
    (`QOdmrgCI_array_HM.slurm`, httc_high_mem / httc_testing_hm). Inputs exist for all 60 points.
    * **(8e,6o) site layout differs from (12e,8o).** The QICAS file has `NINACTOR = 2`: in the 32 sites,
      orbitals 3–4 are QICAS inactives and the 6-orbital window is sites 2–7 (orbitals 5–10). For (12e,8o),
      `NINACTOR = 0` and the window is sites 0–7. `o2_make_qicasorb_dmrgci.py` (SOCC),
      `o2_entanglement_diagram.py` and `o2_entanglement_proposals.py` now read `NINACTOR`/`NACTOR` from the
      `.qicas.h5`. Triplet SOCC = `22u222u0…`.
    * The run names carry a tag (`act8r32m32`), so the scripts take spin = field 2 and geom = second-to-last.
    * `o2_mutinf.py plot` still assumes the 8-site window and `r_of` = field 3. It was not used here.

17. **[cluster]** **Iteration scan for `scan_8e6o_ref12e32o_m32`, triplet 1.2075 Å: inputs written 2026-12-08, not submitted.**
    It repeats `iterscan_triplet_12075` (the (12e,8o) m32 one, now `iterscan_triplet_12075_BESTQICASvsCASSCF_DMRGmuchlower`)
    for the (8e,6o) target. It was made with
    `o2_make_iterscan.py --spin triplet --geom 12075 --target 8e6o --iters 1-30,32-60:2,65-120:5`
    (m = 32, `conv_thresh = 1e-8`), which gives scan `triplet_12075_8e6o`, 57 iteration inputs plus the ref job, in
    `prep_dir/iterscan_triplet_12075_8e6o/`. The reference RDMs go to `O2/iterscan_triplet_12075_8e6o/ref/`.
    * The ITER list goes to 120, not 100, because QICAS at this point (249769) took 119 steps (FQI flat after ~85).
    * `QUNE` was deleted by hand from the ref input's final RASSCF, to match the scan (item 14). The iterations run no CASSCF.
    * **[cluster]** The reference DMRG is rerun: the scan's `results_state.0.h5` was not archived, and its scratch is gone.
    * There is an older `iterscan_triplet_12075_8e6o` (Sep 2026, ref 223132, pre-2026-11-02 code) in the off-home
      archive (`09_data_archive_2026-11-27.md`). It has the same name, so keep the two apart when filing.
    * **[cluster]** Submit: `bash prep_dir/iter_scan.sh triplet_12075_8e6o` (the ref job, then the array of 57 with `afterok`).
    * **[cluster]** **Done 2026-12-08 10:36.** 249842_37 took 12 min in Slurm (Molcas wall 551 s, 48 sweeps, 19.6 GB). The
      (12e,8o) point took 1:55 (5967 s, 288 sweeps, about 3 cores used of 16), so that run is the slow one.
      "After" s1 matches QICAS's `ORBITAL_ENTROPIES_FINAL` to 0.013 (sorted). "Before" matches
      `ORBITAL_ENTROPIES_INITIAL` to 1e-13.
    * Before → after: Σs1 1.737 → 1.483, ΣI 0.661 → 0.546. The 6-orbital window holds 41 % → 60 % of ΣI
      (window–rest 47 % → 29 %), and 61 % → 68 % of Σs1. Before, the 6 largest-s1 SCF orbitals are 5–9 and 17.
      Orbital 15 (s1 0.13) falls outside them. For comparison, the (12e,8o) window holds 59 % → 67 % of ΣI.

18. **The scans of 2026-11-24/25 and 2026-12-08** (read 2026-12-09 from each
    `o2_scan.csv`; every run ended `_RC_ALL_IS_WELL_`, 60 points unless the table
    says otherwise). The metrics: "sweeps" is the reference DMRG sweep count;
    "SCF lost" lists the points where the CASSCF on QICAS orbitals lands > 50 meV
    above the baseline CASSCF; "gap" is the CASCI on QICAS orbitals minus the
    baseline CASSCF, as median/max in eV.

    | scan | spin | sweeps (med) | QICAS conv | SCF lost (Å, eV) | gap med / max |
    |---|---|---|---|---|---|
    | ref12e32o m32 (best, for scale) | S / T | 52 / 64 | 30 / 30 | none | 0.15/0.24, 0.19/0.23 |
    | **8e6o** ref12e32o m32 | S / T | 70 / 66 | 30 / 30 | none | 0.20/0.31, 0.20/0.60 |
    | ref12e32o m16 | S / T | 38 / 48 | 30 / 29 | none | 0.20/0.52, 0.19/**8.95** |
    | ref12e32o m8 tol1e-4 | S / T | 6 / 4 | 30 / 27 | T 1.00, 1.15, 1.2075 (+0.7…+1.3) | 0.20/0.70, 0.48/1.62 |
    | ref12e32o m4 | S / T | 6 / 6 | 30 / 26 | S 0.95, 1.15; T 1.10, 1.15, 1.25 (+0.5…+1.5) | 0.56/1.18, 0.80/**11.0** |
    | ref12e32o m4 tol1e-4 | S / T | 2 / 2 | 29 / 28 | S 0.95, 1.15; T 0.90–1.15 (5 points) | 0.63/1.32, 0.90/**11.0** |
    | ref12e26o m32 tol1e-2 | S / T | 2 / 2 | 30 / 28 | none | 0.37/0.80, 0.43/1.06 |
    | ref12e26o m16 tol1e-2 | S / T | 1.5 / 1 | 30 / 28 | T 1.20 (+1.30) | 0.49/1.00, 0.67/2.57 |
    | ref12e26o m8 tol1e-2 | T only (30) | 1 | 28 / 30 | T 1.05–1.15 (+0.9…+1.2) | 0.74/**10.8** |
    | ref12e26o m8 tol1e-4 | T only (30) | 2 | 29 / 30 | T 1.00, 1.05, 1.15 (+0.7…+1.2) | 0.73/2.22 |

    * **The (12e,32o) reference degrades gracefully with m and threshold.** Going
      m = 32 → 16 → 8 (1e-4) → 4 raises the singlet gap median 0.15 → 0.20 →
      0.20 → 0.56 eV. At m = 4 a single DMRG sweep or two is enough to put the
      triplet near equilibrium (0.9–1.25 Å) in the wrong CASSCF minimum. A lost
      point always loses the same amount, whichever scan it is in: triplet
      1.00 Å is +0.74 eV, 1.15 Å is +1.15 eV and 1.2075 Å is +1.33 eV every
      time. That means a few fixed wrong solutions, not noise. Near equilibrium
      the triplet CASCI sits 1.7–2.4 eV above the CASSCF in the m4 and 26o m8
      scans.
    * **Dropping the 6 highest virtuals (26o) hurts more than lowering m.** At
      m = 32 tol 1e-2 the 26o gap (0.37/0.43) is twice the 32o one at the same
      settings (0.17/0.28). The 5-sweep cap means every 26o reference stops
      after 1–4 sweeps.
    * **The ~9–11 eV triplet spike** (items 3 and 9) shows up at **1.50 Å** in
      both m = 4 scans and in 26o m8 tol1e-2, and at **1.60 Å** in 32o m16. It
      is absent at 32o m8 tol1e-4, at 26o m16/m32 and at m32. It moves between
      the two points and does not follow the reference quality monotonically.
    * **The 26o m8 tol1e-4 singlet array `241862` never landed.** No singlet
      run of it is on disk in either snapshot, and its scan folder is
      triplet-only. The same holds for 26o m8 tol1e-2.

19. **The (12e,32o) m = 32 DMRG-CI reference is not bit-reproducible between reruns (2026-12-15).** Same input,
    same start (first microiteration bit-identical); runs part at ~1e-15 Eh from multithreaded summation order
    (**[cluster]** also on the same node, 8 threads). With m = 32 and noise 0.01 in the first sweeps this grows past
    1e-6 Eh within sweeps 0–10; most points end in the same minimum (< 1 µEh), but some stall in another one
    (seen: up to 122 meV singlet, 43 meV triplet, different sweep counts). **To compare QICAS settings cleanly,
    rerun only `&QICAS` from the same stored reference RDMs (`RDMS =`, as the iterscans do), or run the DMRG
    single-threaded.**

20. **[cluster]** **Submitted 2026-12-15: three QICAS orderings on one shared reference per geometry** (singlet array
    `254052`, triplet `254053`, `QICAS.molcas_O2geom_array_HM.slurm`, `--array=0-29%10`, 8 CPUs / 20 GB / 5:55,
    httc_high_mem / httc_light_HM; templates `prep_dir/O2_qicas_{singlet,triplet}.inp` via `INP_TPL`; runs land as
    `O2_qicas_<spin>_<geom>_<jobid>`). Each job: (8e,6o) baseline CASCI + CASSCF; one (12e,32o) DMRG-CI reference at
    m = 32, **`conv_thresh` 1e-6, `nsweeps` 5** (deliberately less converged than item 15's 1e-8 / 100000); then three
    `&QICAS` blocks from the same `RDMS`, each followed by CASCI + CASSCF: `HYBR`, no ordering keyword (NONE/NONE), and
    `EREOrder` (ENTROPY/ENTROPY). Outputs `qicas_{HYBR,NONE,ENTR}.h5`, `8e6o_qicas_{HYBR,NONE,ENTR}_cas{CI,SCF}.h5`.
    Sharing the reference inside one job removes the rerun noise of item 19 from the ordering comparison.
    The template headers still describe an older (12e,26o) m = 8 run. **Sorted and analysed 2026-12-16** into the three
    `scan_8e6o_ref12e32o_m32_tol1e-6[_ord…]` scans (Layout, "Several QICAS variants"). 59/60 "Happy landing"; triplet
    3.25 Å (`254137`) stopped when the CASSCF on the NONE orbitals did not converge, so it has no ENTR. Results: item 22.

21. **[cluster]** **Submitted 2026-12-15: (8e,6o) quintet scan, HYBR only, tight reference** (array `5795562` on the
    **serial** cluster, `QICAS.molcas_O2_Tgeom_array_serial.slurm` defaults: serial_std, QOS cm4_serial, 16 CPUs, 20 GB,
    23:55, tasks 0–29 %10; `INP_TPL=O2_qicas_quintet`; runs `O2_qicas_quintet_<geom>_<jobid>`). Template
    `prep_dir/O2_qicas_quintet.inp` (kept; the per-geometry `O2_qicas_quintet_<r>.inp` were deleted 2026-12-16, and every
    archived quintet log echoes the full input): `Spin = 5` everywhere; (8e,6o) baseline; (12e,32o) DMRG-CI reference at m = 32 with
    item 15's **`conv_thresh` 1e-8, `nsweeps` 100000**, `SOCC = 2222uuuu` + 24 zeros (4 open shells on RHF MOs 7–10, about
    ⁵Πg near r_e; which orbitals those are changes with r); one `&QICAS` with `HYBR`, CASCI + CASSCF with the standard
    names. Differs from item 15 only in spin; 16 instead of 8 CPUs, so wall times are not directly comparable.
    **Sorted and analysed 2026-12-16** into `scan_8e6o_ref12e32o_m32`, next to item 15's singlet and triplet (same
    scan settings); `o2_layout.RUN`, `o2_scan` and `o2_plots` know `quintet`. 28/30 "Happy landing"; 0.95 and
    3.25 Å stopped when the CASSCF on QICAS orbitals did not converge. Results: item 22.

22. **Results of items 20 and 21 (2026-12-16).** Figures and table across the orderings:
    `analysis/o2_order_compare.{png,csv}` and the cumulative view `analysis/o2_order_cumulative.png` (`py4qiqas/o2_order_compare.py`). Per-scan figures in each scan's `analysis/`.
    * **HYBR and NONE give the same answer.** CASCI on QICAS orbitals agree to < 1 meV at 57 of 60 points, and to
      15 meV at worst (singlet 1.45 Å). NONE needed fewer QICAS steps for the triplet (6814 against 8844 in total,
      and HYBR hit the 1000-step cap at triplet 0.90/0.95 Å, where NONE converged in 301/368).
    * **ENTROPY (`EREOrder`) loses two active electrons at 16 of 59 points**: QICAS ends with `N_ActEl` ≈ 6.0 for the
      (8e,6o) target at singlet 1.40–1.90 Å and triplet 1.05–1.20 and 1.70–2.20 Å. HYBR and NONE never lose one
      (`N_ActEl` 7.95–7.97 everywhere). Exactly those points are where ENTR departs from HYBR. Everywhere else ENTR
      gives HYBR's energies, usually with the same number of steps.
      The departures go both ways. Triplet 1.05–1.20 Å: CASCI 0.7–1.2 eV and CASSCF 0.24–0.60 eV above HYBR's.
      **Singlet 1.40–1.90 Å: the CASSCF from ENTR orbitals is 0.42–0.55 eV *below* the baseline and HYBR CASSCF**
      (CASCI 0.37–0.52 eV below HYBR's), and triplet 1.8–2.2 Å is 0.11–0.39 eV below. So at those r the baseline
      CASSCF is not the lowest (8e,6o) solution. Which orbitals the lower solution holds is **not checked yet**:
      it could be the better valence space or a non-valence one. Until it is, treat "lost electrons" as a QICAS
      failure (wrong space for the target) that happens to lead the CASSCF somewhere else.
    * **The cheap reference (1e-6, 5 sweeps) is 0.03–1.4 eV above item 15's 1e-8 reference** (the triplet is
      worst, 0.3–1.4 eV at 0.9–1.3 Å). It costs about a third of the time (median 310/333 s against 1008/932 s,
      singlet/triplet). It barely matters for the singlet, where the median CASCI − lowest CASSCF is 0.20 eV
      either way. For the triplet it does: median 0.27 against 0.20 eV, worst 0.93 eV at 1.70 Å, where the HYBR
      CASSCF also lost the solution (+0.51 eV). Item 19's rerun noise is part of this difference, because the
      references are different runs.
    * **Quintet: QICAS loses 1–2 active electrons at 26 of 30 points** (`N_ActEl` 5.98–7.00). The CASCI on QICAS
      orbitals is then **6–76 eV** above the CASSCF. It is usable only at 2.4, 2.8, 3.5 and 3.75 Å (0.12–0.19 eV,
      `N_ActEl` 7.95), plus 1.15 and 1.2075 Å (0.51–0.53 eV, `N_ActEl` 6.98!). The CASSCF repairs the orbitals: at
      0.90 and 1.05–1.2075 Å the QICAS-orbital CASSCF lies 0.10–0.58 eV *below* the baseline quintet CASSCF, and
      it fails only at 0.95 Å (not converged, +1.9 eV). Q − T (baseline CASSCF) runs from 18.8 eV at 0.90 Å to
      0 at ≥ 3.5 Å, as both go to O(³P) + O(³P). The QICAS cap (1000 steps) was hit at 7 points. So the HYBR
      recipe that works for S and T fails for this high-spin state. The cause (the reference DMRG, whose SOCC puts
      the four open shells on RHF MOs 7–10, or QICAS itself) is open.

23. **[cluster]** **Submitted 2026-12-16: the three orderings again on an all-electron (16e,34o) reference** (singlet array
    `5797930`, triplet `5797931`, **serial** cluster, `QICAS.molcas_O2_Tgeom_array_serial.slurm` defaults: serial_std, 16 CPUs,
    20 GB, 23:55, tasks 0–29 %10; `INP_TPL=O2_qicas_{singlet,triplet}`). Same templates as item 20 (baseline (8e,6o); m = 32,
    `conv_thresh` 1e-6, `nsweeps` 5; HYBR / NONE / `EREOrder` on one shared reference) except the reference: `Inactive = 0`,
    `Nactel = 16`, **`Ras2 = 34`**, `SOCC = 22222222` + 26 zeros (singlet), `2222222uu` + 25 zeros (triplet). The point is a
    larger reference to make the orderings differ. 34, not 32: (12e,32o) with `Inactive = 2` spans orbitals 3–34, so
    (16e,34o) adds the two O 1s and drops no virtual; (16e,32o) would have cut at 32|33, whose SCF gap falls to 0.02 eV
    (1.40 Å) along the scan, against 1.36 eV at 34|35 (`o2_window_gaps.csv` of item 20). The sorter will file them as
    `scan_8e6o_ref16e34o_m32_tol1e-6[_ordnone-none|_ordentropy-entropy]`. Template headers still describe an old run.

### Iteration scans (2026-09-29/30, `iterscan_*`)

**[cluster]** These were never in this file. Each one takes one geometry (r = 1.2075 Å) and one
reference (`ref/`, a full QICAS run) and re-runs `&QICAS` from the reference RDMs
(`RDMS =`), capped at N iterations, followed by the CASCI on those orbitals.
The point is to see how fast the CASCI answer converges with the number of
QICAS steps. Inputs come from `py4qiqas/o2_make_iterscan.py` and are submitted
with `prep_dir/iter_scan.sh` (the reference job, then an array with
`afterok`). Analysis: `analysis/iterscan_<scan>/iterscan_<scan>.csv` plus
log-log plots.

| scan | target | ref m | iterations (array) | full QICAS (`ref` row): steps, CASCI−CASSCF | first iteration below 0.3 eV |
|---|---|---|---|---|---|
| `iterscan_triplet_12075[_BEST…]` | (12e,8o) | 32 | 53 (`222826`…, up to 100) | 93, 0.17 eV | 4 |
| `iterscan_triplet_12075_8e6o` | (8e,6o) | 32 | 76 (`223134`…, up to 950) | 94, 0.18 eV | 6 |
| `iterscan_singlet_12075_8e6o` | (8e,6o) | 32 | 76 (`223009`…, up to 950) | 213, 0.10 eV | 4 |
| `iterscan_singlet_12075_m8` | (12e,8o) | 8 | 56 (`222881`…, up to 450) | 420, 0.06 eV | 3 |
| `iterscan_singlet_12075_m8_8e6o` | (8e,6o) | 8 | 57 (`222951`…, up to 800) | 480, 0.11 eV | 3 |

After the first step the CASCI sits 0.66–1.05 eV above the CASSCF. **Three to
six QICAS steps are enough to get within 0.3 eV.** The remaining hundreds of
steps buy the last 0.1–0.2 eV. The 08Dec snapshot copies only the two triplet
series.

### DMRG-CI on QICAS orbitals in the reference space (2026-12-08, `qicasorb_dmrgCI_*`)

**[cluster]** This takes the QICAS orbitals of a finished scan point and runs a **(12e,32o)
DMRG-CI, m = 32, tol 1e-8**, on them instead of on the SCF orbitals. The
question is whether QICAS orbitals also make the *reference* cheaper. The
inputs (`prep_dir/O2_QOdmrgCI_<spin>_<r>.QIorbs.h5`) point at the m32
(12e,8o) scan (`qicasorb_dmrgCI_m32`) and at the (8e,6o) m32 scan (`…_8e6o`).
`jobs.txt` lists all 60 points, but **only array task 37 (triplet 1.2075 Å)
is on disk** in each: `249739` and `249842`.

| orbitals | DMRG-CI (12e,32o) m32 | vs SCF-orbital reference |
|---|---|---|
| SCF (scan reference, `222010`) | −149.97118 Eh | — |
| QICAS (12e,8o) | −149.98282 Eh | **−0.32 eV** |
| QICAS (8e,6o) | −149.98770 Eh | **−0.43 eV** |

At the same m, the reference DMRG on QICAS orbitals is clearly lower. This is
what the `_DMRGmuchlower` in the renamed folders refers to.

**[cluster]** *(History. The triplet half landed and is sorted; the singlet half did not. Results are in item 18.)*
**Submitted 2026-11-24: singlet array `241862` (`httc_std`), triplet array `241863` (`httc_high_mem`):** a **(12e,26o)** reference (`Inactive = 2`,
`Nactel = 12`, `Ras2 = 26`; SOCC `222222` + 20 × `0` singlet, `22222uu` + 19 × `0` triplet), m = 8,
`conv_thresh = 1e-4`, **`nsweeps = 5`** (was 100000, i.e. uncapped). The (12e,32o) reference of
`scan_12e8o_ref12e32o_m8` with the last 6 virtuals dropped; target, baselines and QICAS block unchanged. Three
things differ from `scan_12e8o_ref12e32o_m8` (reference size, threshold, sweep cap), so it is not a one-variable
test. The sorter will file it as `scan_12e8o_ref12e26o_m8_tol1e-4`. The sweep cap is not in the folder
name, only in the logs.
