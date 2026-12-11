# O2 bond-stretch scan

Second system, started 2026-09-16: QICAS along the O–O distance of O2, singlet
and triplet, 30 geometries each. The point is a small, cheap system with a real
bond-breaking coordinate, where the target only has to be the valence space and
the reference only has to be big enough to recover it at every r.

The earlier O2 runs (`O2_qicas_triplet_218148`, `O2_qicas_triplet_noSym_218130`,
`O2plus_qicas_doublet_218099`) are in `Old_testing/` and predate the workflow
file layout; nothing here builds on them.

Last updated 2026-12-09 (inventory of `Implementation_data_27Nov2026` and
`_08Dec2026`; item 10, iterscans, qicasorb).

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
| `scan_8e6o_ref12e32o_m32` | (8e,6o) | 32 | 1e-8 | 249726–249765 | 249727–249791 | 2026-12-08; **only in `Implementation_data_08Dec2026`** |

**Where the scans are.** Every row through `ref12e32o_m4_tol1e-4` is in
`Implementation_data_27Nov2026/O2/`. `Implementation_data_08Dec2026/O2/` holds
only the new `scan_8e6o_ref12e32o_m32`, the two `qicasorb_dmrgCI_*` folders
(below), and copies of the m32 (12e,8o) scan and two iterscans. **Renamed:**
`scan_12e8o_ref12e32o_m32` is now
`scan_12e8o_ref12e32o_m32_BESTQICASvsCASSCF_DMRGmuchlower` in both snapshots, and
`iterscan_triplet_12075` is now `iterscan_triplet_12075_BESTQICASvsCASSCF_DMRGmuchlower`
(its analysis folder kept the old name). Six scans have their own
`casscf_casci/`: `scan_8e6o_ref12e32o_m16`, the m32 (12e,8o) scan and the four
2026-11-25 scans. The others, including the new `scan_8e6o_ref12e32o_m32`,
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
  scan_<target>_ref<ref>_m<m>[_tol<t>]/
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
* This is **not** the CopperOx archive (`reference_runs/`, `qicas_runs/`,
  `casscf_and_ci_runs/`, `05_tooling.md`): O2 has one basis and one symmetry, and
  the scan is the unit every O2 figure is drawn for.

**New runs land flat in `O2/`** (`run_calc_slurm` writes
`O2/<template>_<tag>_<jobid>/`). Sort them with `py4qiqas/o2_sort_runs.py`: it
does a dry run unless you pass `--apply`, reads the scan from each log, and
skips a run whose log is not closed yet. Then re-run the analysis
([`05_tooling.md`](05_tooling.md), O2 section).

## Geometries

`prep_dir/geom_trajectories/O2_<r·10⁴>.xyz`, O at the origin, second O on z;
`O2_12075` = 1.2075 Å. `sampling.md` there asks for ~55 points; the scan uses
30, keeping its regions with a coarser step:

| index | region | r (Å) |
|---|---|---|
| 0–1 | repulsive wall | 0.90 0.95 |
| 2–13 | equilibrium / FC | 1.00–1.50 by 0.05, plus 1.2075 |
| 14–18 | crossing / Herzberg–B | 1.60 1.70 1.80 1.90 2.00 |
| 19–23 | intermediate | 2.20 2.40 2.60 2.80 3.00 |
| 24–29 | long range | 3.25 3.50 3.75 4.00 4.50 5.00 |

The array index maps to these in order; the table is also in the slurm header.

## Inputs and submission

`prep_dir/O2_qicas_singlet.inp` and `O2_qicas_triplet.inp` are the templates,
identical except `Spin`. They carry a placeholder, not a geometry:

```
>> COPY …/prep_dir/geom_trajectories/O2_XXXXX.xyz $CurrDir/O2_current.xyz
```

Each array task `sed`s `O2_XXXXX` → `O2_<tag>` into
`prep_dir/<template>_<tag>.inp` and hands that to `run_calc_slurm`; it aborts,
writing to `O2/Slurm_sbatch.log`, if the xyz file or the placeholder is missing.
`QICAS.molcas_O2geom_array.slurm` defaults to the singlet template,
`QICAS.molcas_O2_Tgeom_array.slurm` to the triplet, and
`QICAS.molcas_O2geom_array_HM.slurm` is the `httc_high_mem` variant; another
template goes in with `sbatch --export=ALL,INP_TPL=<name> …`. Jobs run on the
**`httc` cluster**: `squeue` without `--clusters=httc` (or `all`) shows nothing.
Slurm output goes to `O2/O2_geom_qicas_%A_%a.slurm{out,err}`.

**The templates are edited in place between scans**, so `prep_dir/` only shows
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

The first arrays (`221688`, `221690`) ran the baseline CASCI as O2⁴⁺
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

10. **The scans of 2026-11-24/25 and 2026-12-08** (read 2026-12-09 from each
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

### Iteration scans (2026-09-29/30, `iterscan_*`)

These were never in this file. Each one takes one geometry (r = 1.2075 Å) and one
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

This takes the QICAS orbitals of a finished scan point and runs a **(12e,32o)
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

*(History. The triplet half landed and is sorted; the singlet half did not. Results are in item 10.)*
**Submitted 2026-11-24: singlet array `241862` (`httc_std`), triplet array `241863` (`httc_high_mem`):** a **(12e,26o)** reference (`Inactive = 2`,
`Nactel = 12`, `Ras2 = 26`; SOCC `222222` + 20 × `0` singlet, `22222uu` + 19 × `0` triplet), m = 8,
`conv_thresh = 1e-4`, **`nsweeps = 5`** (was 100000, i.e. uncapped). The (12e,32o) reference of
`scan_12e8o_ref12e32o_m8` with the last 6 virtuals dropped; target, baselines and QICAS block unchanged. Three
things differ from `scan_12e8o_ref12e32o_m8` (reference size, threshold, sweep cap), so it is not a one-variable
test. The sorter will file it as `scan_12e8o_ref12e26o_m8_tol1e-4`. The sweep cap is not in the folder
name, only in the logs.

**Open:** where between 1e-2 and 1e-8 the triplet CASCI on QICAS orbitals
recovers m = 32 quality; 1e-4 or 1e-5 is the obvious next scan.
