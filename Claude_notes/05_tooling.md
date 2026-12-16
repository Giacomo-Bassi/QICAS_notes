# Analysis code in `py4qiqas/`

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

All scripts take run directories as positional arguments and default their output
to `analysis/<basis>/<symmetry>/` beside the runs. The O2 scripts (`o2_*.py`,
[below](#o2-scripts-o2_py)) take **scan folders** instead and write to the
scan's `analysis/`.

| script | question it answers |
|---|---|
| `qicas_report.py` | **Is this run trustworthy?** Settings, sweep counts, energies, the QICAS trace, entropy assignment, and an explicit list of problems. Start here. |
| `plot_qicas_energies.py` | Total energies of each workflow step, one point per run, split into **one figure per study**. Also owns `untrusted()` and `collapsed_baselines()`, the cross-run "can this point be believed" tests the other plots import. |
| `plot_qicas_vs_bonddim.py` | What is left of the CASCI→CASSCF gap vs the reference bond dimension, one series per reference space. **See findings §3 and §15 before believing it.** |
| `plot_qicas_timings.py` | **What does QICAS cost?** Wall time of the plain CASSCF against the two QICAS routes. |
| `plot_basis_sets.py` | **Does the same calculation behave the same in another basis?** The one figure that crosses the basis-set level on purpose. |
| `compare_activeMOs.py` | \|det S\| between the active spaces of two calculations — 1 means the same space. |
| `run_analysis.sh` | Runs all of the above over a project folder, once per basis set and symmetry. |
| `o2_*.py` | The O2 bond-stretch scan: sorting runs into scans, per-scan figures, and the comparison across scans. [Own section](#o2-scripts-o2_py). |
| `sort_results.sh` | Files a finished run into `reference_runs/`, `qicas_runs/` and `casscf_and_ci_runs/`, under its basis set, space and symmetry. The analysis reads only what it filed. Since 2026-11-09 it strips the unread bulk from every `.h5` it files and hard-links the copies it puts into a second or third tree ([below](#a-slim-archive-archive_slimpy-2026-11-09)). Since 2026-11-30 it also files a `<t>_qicas_dmrgCI.h5` (DMRG-CI on the QICAS orbitals, `28e32o_56oDS`) with its QICAS set; `qicas_report.py` does not read it yet. |
| `archive_slim.py` | `strip`: drops `CI_VECTORS` and `integrals_binary` from archived `.h5` files after checking everything else is unchanged. `link`: hard-links byte-identical files. [Own section](#a-slim-archive-archive_slimpy-2026-11-09). |

## Scan subfolders in the (28e,32o) trees: one folder per plotted line (2026-12-11)

The runs in `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/` and `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/` sit one level deeper,
in **one folder per line of `28e32o_trajectory.png`**, holding exactly that line's F00…F100 points. When one job feeds
two lines (`243696`–`243700`: m = 128 and m = 256; `243708` and the `244184` family: reference and m = 256 CI), its run folder appears
in both scan folders. **Each copy holds only its own line's files**, and every file still exists exactly once:
* the logs (`.log`, `.QCMaquis.log`, `run_scripts.log`) are hard-linked into both copies, because they are the run's record and
  the plots read energies from them;
* `_dmrgCI_m128.h5` / `_dmrgCI_m256.h5` (and their `Ortho_energy_set_*.png`) are only in the matching CI folder;
* the QICAS orbitals `.28e32o_qicas.h5` (and the reference PNG) are only in `scan_ref64/` / `scan_ref16/` themselves.

**Nested by orbital source (2026-12-11, later).** In the qicas tree a `scan_ref*/` folder holds the jobs that *made* the QICAS
orbitals (SCF → (28e,56o) reference DMRG → QICAS → `.28e32o_qicas.h5`). Under it, one `CI_*/` folder per CI-only rerun on those fixed
orbitals (only m or the orbital order changes; each CI log reads a staged copy named after the `scan_ref*` job id):

```
28e56o/
  scan_ref64/            reference m = 64 + QICAS orbitals; plotted: ref_dmrgCI. F00 243708, F20–F100 241940 family
                         (+ their first final CI, `_dmrgCI.h5`, asked m = 512 but ran m = 64: unplotted, only copy)
    CI_m128/             28e32o_qicas_dmrgCI_m128        F00 5780277, F20–F100 243696–243700
    CI_m256/             28e32o_qicas_dmrgCI_m256        F00 243708 (made its own orbitals too), F20–F100 243696–243700
    CI_m256fiedler/      28e32o_qicas_dmrgCI_m256fiedler F20–F100 5783546 (F00 in instructive_fails/)
    CI_m512fiedler/      28e32o_qicas_dmrgCI_m512fiedler F20–F100 252611  (F00 in instructive_fails/)
    CI_m1024cold/        28e32o_qicas_dmrgCI_m1024cold   F60 253443 only (default order; F00/F20/F40/F80/F100 of 253319 in instructive_fails/)
  scan_ref16/            reference m = 16 + its own QICAS orbitals; plotted: ref_dmrgCI@ref16. 244184 family
    CI_m256/             28e32o_qicas_dmrgCI_m256@ref16  244184 family
```

| baseline tree | folder | runs |
|---|---|---|
| casscf | `scan_{hfDMRGCI,hfDMRGSCF,qicasDMRGSCF}_m{128,256}/` (one per baseline line) | one array each |

Unplotted steps stay where their job is, for example the m = 64 CI of `241940` in `scan_ref64/` and the failed m = 512 of `243696`.
`plot_28e32o_trajectory.py` / `plot_28e32o_timings.py` search recursively and read each run name once. Their output is unchanged by
the regrouping: the trajectory CSV is byte-identical, and the timings CSV has the same rows. `make_28e32o_{m512_warm,m512cold,m1024,fin512}_inputs.py`
find the copy of a run that holds `.28e32o_qicas.h5` (`run_dir()`, always in `scan_ref64/`). **The generic tools still assume the flat depth** (`sort_results.sh`,
`run_analysis.sh`, `qicas_report.py`). They never read these trees: the runs were filed by hand, and `qicas_report` cannot read
`_dmrgCI.h5`. Even so, file a new (28e,32o) run into its line's `scan_*/` folder by hand, and do not point `run_analysis.sh` here.

## Archive levels: basis set and symmetry (2026-09-15)

Every tree opens with the basis set and files the point group right below its
first space:

```
reference_runs/<basis>/<ref>/<symmetry>/<run>/
qicas_runs/<basis>/<cas>/<symmetry>/<ref>/<run>/
casscf_and_ci_runs/<basis>/<cas>/<symmetry>/<run>/
analysis/<basis>/<symmetry>/                      figures and qicas_report.csv
analysis/qicas_report.csv                         every flavour in one table
```

**Why.** Two basis sets are two Hamiltonians. Two symmetries share the Hamiltonian
but not the orbital windows: a C1 `Inactive`/`Ras2` slices the energy-ordered SCF
orbitals, a D2h one slices each irrep. So the C1 and D2h CASSCF of one target need
not be the same solution (§25), and a C1 reference window cannot be compared with
a D2h one. Without the levels, VQZP `221364`, which has no in-run baseline,
borrowed the VTZP `F00` zero; and the nosym scan's baselines would have been
deduplicated away against the D2h ones, leaving its answers measured from the
D2h zero.

**Where the names come from** — the log, never the input or the run name:

* **`<basis>`**: the first `basis =` line of the input echo, falling back to the
  resolved `Basis set label:` lines. Each entry is split into element, type (upper
  case) and contraction (lower case), sorted by element. One basis everywhere
  gives `ANO-RCC-VTZP`. One type with per-element contractions gives
  `ANO-RCC_Cu-10s9p8d5f4g_O-8s7p4d3f` (the `_large` inputs). Anything else gives
  `Cu-ANO-RCC-VTZP_O-ANO-RCC-VDZP`. The rule exists twice, `basis_set` in
  `sort_results.sh` and `qicas_report.basis_name`, checked to agree on every log
  in the project plus ten edge cases. **Keep them in step.**
* **`<symmetry>`**: the group of the log's `Character Table for` line, so what the
  run got (`C1` for `group = nosym`), not what was asked. §21's C2v typo would be
  a flavour of its own. `point_group` in both places.

**Where they are grouping keys** — everywhere the geometry already was:

* the baseline a run borrows (`baseline_twin`), and the archive's one baseline
  per (basis, CAS, symmetry, geometry);
* the CASSCF zero (`plot_qicas_energies.zero_key`) and the variational checks
  (`untrusted`, `cross_run_checks`, `nesting_check`);
* the figures. `run_analysis.sh` runs every script once per `<basis>/<symmetry>`;
  `analysis_dir()` picks that folder whenever the runs passed share it. Called on
  a mix, the energy plots write each flavour to its own folder,
  `plot_qicas_vs_bonddim.py` and `plot_cas_spaces.py` keep the flavour with most
  runs and name the others, the timing rows are labelled, and
  `compare_activeMOs.py` skips calculations in another flavour (they have no
  common AO basis to overlap in);
* the report prints `basis set` and `symmetry` for every run, and the CSV carries
  both as columns.

**Nothing to draw is not a failure.** A plot script with nothing to plot exits with
`NOTHING_TO_PLOT` (3, `qicas_report.py`); `run_analysis.sh` says so and carries on
with the next flavour, and stops on any other non-zero exit. Today VQZP has no
energy figure (two runs per geometry) and no cost figure (no in-run baseline).

**Per-target baselines.** The nosym and `_large` inputs write
`<run>.<NeMo>_no_qicas_cas{SCF,CI}.h5`, one baseline per target, instead of one
`no_qicas_cas*` per run. Both are understood: `qicas_report.BASELINE_FILE` /
`step_label`; `belongs_to` gives a per-target baseline to its own target only;
`sort_results.sh` files each into its own `casscf_and_ci_runs/<basis>/<NeMo>/<symmetry>/`,
refuses one whose RASSCF block is in another space, and counts either naming as
"already held"; `plot_qicas_timings.py` routes over the target's own baseline.

**C1 logs parse.** `IRREP_ROW` takes 1–8 numbers and `CHAR_ROW` 1–8 characters, so
a nosym window is read (the nested-space check works inside C1) and orbitals are
labelled `a - 33`. No D2h log has a row the wider patterns newly match. The QICAS
population tables of a C1 log also lack the irrep column, so `POP_ROW` now takes it
as optional (irrep 1). Until that fix, a C1 run had no entropy summary, no check
for stranded entangled orbitals and no entropy figure, with no warning (found on
`221411`).

**[cluster]** **Copy-back from scratch.** `run_molcas_slurm.sh` (`~/code/bashScripts`) copied only
`<NeMo>_qicas*.h5` back; it now copies `<NeMo>_no_qicas_cas{SCF,CI}.h5` too.
`221401` started before the change, so its four baselines are only in scratch.

**Old layouts are refused.** `sort_results.sh` stops, naming what to move, if a
space folder sits directly under a root or a run or reference space directly
under `<basis>/<space>/`.

**Migration, 2026-09-15.** Every archived run moved under `…/ANO-RCC-VTZP/…/D2h/`
or `…/ANO-RCC-VQZP/…/D2h/` after the basis and point group were checked in each
of the 126 logs; 3648 files before and after. Stale figures above the new folders
were removed. `reference_runs/ANO-RCC-VTZP/32e80o/` holds two loose files,
`Cu2O2_qicas_8o8e_F00_m256_80orbs_220681.log` and its `QCMaquis.log`, from a run
that never reached "Happy landing". They are not a run directory, and every
script ignores them.

**Regression.** Over all 61 calculations, stdout of every script, before and after
each of the two levels: identical apart from the new basis/symmetry lines,
headings and CSV columns. One ordering wobble predates this: two runs with equal
settings (56o, m = 16, `220026` and `220912`) can swap print order, because
`sorted()` over a set keeps set order on ties. Tested on a scratch project built
from `221401` plus a C1 copy: flavours filed apart, the D2h duplicate
deduplicated, a C1 run with no baseline of its own borrows the C1 one and never
the D2h one.

## QICAS file naming: one set per target space (2026-09-11)

`221036` put two `&QICAS` modules on one reference and named each answer after
its target: `<run>.8e8o_qicas{,_casCI,_casSCF}.h5` and `<run>.16e14o_qicas*`,
instead of `<run>.SU2_qicas*`. Before this change nothing in the pipeline read
those files (§24). Both namings are now understood everywhere, and
`qicas_report.step_label` / `QICAS_FILE` is the one place that knows them.

**A calculation is a (run, target) pair.** Two targets are two wave functions
with two CASSCF zeros, so a two-target run is two calculations:

* **`sort_results.sh`** ties every RASSCF block to the file the `>>> COPY` after
  it writes (pymolcas echoes it between modules), then:
  * files each per-space set under `qicas_runs/<target>/<ref>/<run>/`;
  * warns if a set was computed in another space than its name asks for (§1);
  * reads the baseline's space from its own block, not from "the smallest
    block", which in a two-target run is a QICAS target;
  * now also copies `<run>.results_state.*.h5` (the reference RDMs) into
    `reference_runs/`.

  `SU2_qicas` runs follow the old path. Checked on symlinked copies of `218518`,
  `220912` and `220873`: the output and the archive tree are identical to the old
  script's.
* **`run_analysis.sh`** passes each `qicas_runs/<target>/<ref>/<run>` copy on its
  own, and does not pass the reference copy of a run that has any.
* **`qicas_report.target_space(dir)`** is the target a directory stands for: the
  `qicas_runs/` or `casscf_and_ci_runs/` folder it sits in. For any other copy it
  is the run's only per-space target, or **none** when there are several.
  `run_glob` returns only that target's files (`belongs_to`), and borrows only
  that target's baseline.
* **`parse_log(path, target)`** splits the log per `&QICAS` module, tagged by the
  COPY after it. It returns that target's populations, trace and thresholds. Two
  modules used to land in one trace, and the last module's tables were reported
  for both. `step_spaces` maps each copied file to the space its block computed.
* **Report:** header `[target …]`, one CSV row per target (new column
  `target_cas`), and cross-run checks counted once per run, since targets share a
  reference. New problem line: *"the QICAS CASCI came out (…), not the <target>
  this answer is filed as"*. On the existing data it fires once, on `220393`
  (56o, m = 8, already hollow), whose post-QICAS CAS is **(6e,8o)**.
* **`plot_qicas_energies.py`:**
  * technique from `step_label`;
  * `settings()` carries `target` and `step_spaces`;
  * `untrusted()` now takes the worst violation by gap alone. Two targets of one
    run tie on the gap, and `max()` over the tuples crashed comparing dicts.
* **`plot_qicas_vs_bonddim.py`** keeps **one target CAS** (the commonest; the rest
  are named on stdout), besides one geometry. The "CASCI on SCF orbitals" level
  now comes from the kept runs; it used to be the first CASCI record of any
  geometry.
* **`plot_qicas_timings.py`** builds each run's routes from its own tag
  (`routes(tag)`). It skips a target whose in-run baseline is in another space.
* **`compare_activeMOs.py`** recognises per-space files.

**Regression**, the 55 runs archived before `221036`, old code vs new, all
stdout diffed:
* energies, timings and cas-space comparison: identical;
* report: identical apart from the `[target]` header and the `220393` line above;
* CSV: identical apart from `target_cas`;
* bond-dimension plot: identical apart from dropping (16e,14o).

## Two windows of one size: target variants and reference names (2026-11-01)

The `230043`–`230091` batch (findings §29) broke the assumption that a size names
a window, on both sides of QICAS:

* **Targets.** A, B1 and B2 are all (16e,14o). The input names them
  `16e14o`, `16e14oB1`, `16e14oB2`. A **variant** is whatever follows the size
  and starts with an upper-case letter (`TARGET_TAG` in `qicas_report.py`,
  `target_tag` in `sort_results.sh`). The variant is part of the archive folder
  (`qicas_runs/<basis>/16e14oB1/…`, `casscf_and_ci_runs/<basis>/16e14oB1/…`), so
  each window has its own baseline, zero, figures and CSV `target_cas`. Before
  the fix the sorter skipped `16e14oB1` files **silently**. Checks that compare a
  computed space with the tag compare against the size only (`tag_space`,
  `bare_tag`). In the plots the CAS label is `(16e,14o)B1` (`cas_spaces`); the
  bare space is `bare_space()`. `plot_cas_spaces.cas_window` picks a variant's
  RASSCF block by the file its `>>> COPY` wrote, not by size.
* **References.** `29o` and `29oop` are both (28e,29o). The log gives the
  window, but every script grouped references by `ref_nact_orb`. That would have
  joined the two into one series, and `untrusted()`'s "same space, smaller m"
  bound would have compared them. References now carry a **name**: `ref_name` in
  `qicas_report.collect`, `settings()["ref_name"]` in the plots, and the CSV
  column `ref_space`. The name is the size (`29o`) unless the window is listed in
  `qicas_report.REFERENCE_NAMES`, keyed on (symmetry, Inactive, Ras2). The name
  is what series, colours, scans and figure names group by. The size still
  orders and nests, and the same-space bound also requires the same window.
  `reference_collisions()` warns in the report when two unlisted windows of one
  flavour would share a name. **When a new window of an existing size comes in,
  add it to `REFERENCE_NAMES`.** The archive folder stays `28e29o` for both.
* **Scan names** gain the tolerance when name and m are not enough:
  `scan_29oop_m16_tol1em2` / `_tol1em8`. Before, the second one overwrote the
  first.
* **Bash and locales:** `[A-Z]` in a bash glob or `=~` also matches lower case
  under most locales. `${tag%%[A-Z]*}` cut `16e14o` down to `16`. Use
  `[[:upper:]]`.

Regression on the 61 runs in the archive before the batch: stdout of
`run_analysis.sh` byte-identical, CSV identical apart from the new `ref_space`
column, same figure set.

## Trust is decided by energies only (2026-11-02)

**The DMRG references are meant to be unconverged**: low m, loose tolerance,
few sweeps. So the sweep count is no longer a test. `MIN_SWEEPS` is gone, from
`untrusted()` and from the report's problem list. A run is untrusted, and drawn
hollow, when one of its two final energies fails:

* **the reference energy** breaks a variational bound: above a contained space at
  the same or a smaller m, or above the same window at a smaller m (§23);
* **the QICAS CASCI energy** sits above the CASCI on SCF orbitals of the same
  target and geometry (`VARIATIONAL_SLACK`, 1e-4 eV). The reference handed QICAS
  orbitals worse than HF. The report lists it as a problem too.

When both fail, both reasons are printed. On the archive of 2026-11-02 this flags
8 runs. The old 2–4-sweep flags, ~360 points, are all gone, among them every
1e-2 run. None of the `2300xx` runs is flagged.

## Picking a D2h window: `make_60o_inputs.py --gaps` (2026-11-04)

**[cluster]** `python3 py4qiqas/make_60o_inputs.py --gaps <scf.h5 …>` prints, for each irrep of
the 60o window, the smallest SCF MO-energy gap at its bottom and top cut over
the files given (the findings §27 rule). With no arguments the script writes the
`60o_tol2` inputs and job list into `prep_dir/`.

**[cluster]** **Where to get `scf.h5`.** The archive keeps none. The SCF section of the log
prints virtual orbitals only up to about 0 Eh (`ag` 13), too few for a top cut.
So take `scf.h5` from the scratch of a run that is still alive, or run a bare
`&GATEWAY/&SEWARD/&SCF` with the scan header (a few minutes per geometry). That
SCF reproduces the production SCF energy exactly.

## A slim archive: `archive_slim.py` (2026-11-09)

**[cluster]** On 2026-11-09 the CopperOx archive was 19 GB, and more than 90 % of it was data
no script reads:

| what | size | why it can go |
|---|---|---|
| `CI_VECTORS` in every OpenMolcas `.h5` | 15.8 GB | never read. A (20e,18o) CASCI holds 46e6 CSFs, ~357 MB of a ~358 MB file |
| `parameters/integrals_binary` in `*.chkpfiles/*/props.h5` | 1.4 GB | the reference window's FCIDUMP, up to 72 MB. Only `status/sweep` and `parameters/max_bond_dimension` are read |
| the log, `Analysis_plots_*/` and `.stopped` copied into 2–3 trees | 0.6 GB | byte-identical copies |

What the scripts *do* read from the `.h5` files is small: `MO_VECTORS`,
`MO_OCCUPATIONS`, `MO_ENERGIES`, `MO_TYPEINDICES`, `ROOT_ENERGIES`, `NBAS`,
`NACTEL`, the basis/centre data, `AO_OVERLAP_MATRIX`, and the entropies in
`*_qicas.h5`. All of these are kept.

`py4qiqas/archive_slim.py` handles all three. It is a dry run unless given `--apply`:

```
python py4qiqas/archive_slim.py strip [--apply] <dir|file.h5>...   # drop the two datasets
python py4qiqas/archive_slim.py link  [--apply] <dir>...           # hard-link identical files
```

* **`strip`** rewrites each file without the two datasets into a temporary
  file next to it. It compares every other dataset (value, dtype, shape) and
  every attribute with the original, and replaces the original only if they all
  match; otherwise it says `REFUSED`. Mode and mtime are kept. The root gets
  `slim_stripped = "<what> removed <date> by archive_slim.py"`. A file with
  neither dataset is skipped, so running it again does nothing.
* **`link`** groups files by size, then SHA-1, and replaces each duplicate
  with a hard link to the first copy, in the order the directories are given.
  Every run folder still looks complete to every script, including
  `plot_20e18o_scan.py`, which reads the log of each tree directly.

**`sort_results.sh` now does both when it files a run.** In `copy_into`, a
source that this invocation has already filed somewhere (the log, the plots,
the marker) is `cp -al`'d to that first copy. Every `.h5` that lands is
stripped. Copies use `--remove-destination`, because overwriting a file that is
a hard link would otherwise write through it into the other trees. The sorter's
output marks a copied file with `+`, a hard link with `=`, and a file already in
that folder with `.`.
**A new (20e,18o) run now costs ~2 MB in the archive instead of ~400 MB.**

**What is given up.** A CI vector comes back only by re-running the
CASCI/CASSCF. That is 3–4 h for a (20e,18o) QICAS CASCI and 26–77 h for its
plain CASSCF. A QCMaquis restart from a checkpoint needs its integrals
regenerated (`&SEWARD` plus the same orbitals). The MPS (`mps*.h5`, 0.6 GB in
all) is kept: it is the only copy of the reference wave functions. Orbital
restarts (`*_qicas.h5`, `*_casSCF_stopped_it*.RasOrb`) are untouched. A
hard-linked file is one file under several names, so editing it in place edits
every tree. Replace it instead (`cp --remove-destination`, or
`os.replace`), as both tools do.

**[cluster]** **Applied to the CopperOx archive on 2026-11-09: 19 GB → 1.5 GB.**

* **[cluster]** `strip` processed 697 files with none refused: 4.60 GB from
  `casscf_and_ci_runs/`, 11.24 GB from `qicas_runs/` and 1.43 GB from
  `reference_runs/`.
* **[cluster]** `link` (canonical order `reference_runs qicas_runs casscf_and_ci_runs`)
  replaced 3771 duplicates with hard links, freeing 0.59 GB.
* The trees are now 1016 MB, 266 MB and 82 MB. Most of what is left is the MPS
  checkpoints and the logs.
* Checked by running `QICAS_NO_CACHE=1 run_analysis.sh --force` before and
  after. `qicas_report.csv`, `20e18o_scan.csv` and the whole console output were
  byte-identical.
**O2 slimmed the same day: 3.4 GB → 2.0 GB.**

* **[cluster]** `strip` over `scan_*/` and `iterscan_*/` processed 1303 files with none
  refused, freeing 1.28 GB, almost all of it the integrals in 246 `props.h5`.
  The O2 CI vectors are small.
* **[cluster]** `link` replaced 1825 duplicates (the log copied into
  `qicas/`/`dmrg/`/`casscf_casci/`, and the plots), freeing 0.26 GB.
* **[cluster]** The three `iterscan_*/ref/*.results_state.0.h5` carry `integrals_binary` too.
  It was stripped from them, and they are kept: they hold the 2-RDMs the
  iterscans restart `&QICAS` from (`RDMS =`). `&QICAS` (`read_rdms.F90`) reads
  only `parameters/spin` and `spectrum/results/*` from them. They are most of
  what is left (0.86 GB), together with the MPS.
* Checked with `QICAS_NO_CACHE=1` runs of `o2_scan.py`, `o2_plots.py`,
  `o2_cas_spaces.py` and `o2_iterscan_plot.py` before and after. All 17 CSVs
  and all four console outputs were identical.
* **[cluster]** **`o2_sort_runs.py --apply` now does both** (2026-11-09). A file that goes
  into several pieces (the log, `states_df.csv`, `states_energy_diagram.png`)
  is moved into the first and `os.link`ed into the others, where it used to be
  copied. Every run folder that received files is then passed to
  `archive_slim.strip`. Tested on a scratch O2 folder with a real run rebuilt
  from its three pieces: the log is one inode under three names, and a CI
  vector planted in the baseline was stripped. The dry run does neither.

## `plot_basis_sets.py`

**Added 2026-09-15.** Every other figure stays inside one basis set, because two
basis sets are two Hamiltonians. This one puts the same calculation in each basis
side by side, and may, because it asks no variational question across them: how
does the workflow *behave* in each basis, and how far does each energy move when
the basis grows. The first use is §26.

Output: `analysis/basis_set_comparison_<symmetry>_<geometry>.png`, one per
(symmetry, geometry) with runs in more than one basis. `run_analysis.sh` runs it
once over all runs, after the per-flavour loop, and a result of `NOTHING_TO_PLOT`
is not an error there.

* **Layout.** One column per target CAS that has a CASSCF in at least two bases.
  x is the basis sets, ordered by number of basis functions (`NBAS`), each
  labelled with its contraction and function count. **Top row:** every step
  against the plain CASSCF *of its own basis*; the label at each QICAS CASCI
  point is the share of the CASCI→CASSCF gap it closes. **Bottom row:** the same
  energies against the CASSCF of the smallest basis. That is a basis-set shift,
  not a bound: the bases need not be nested, and the large contraction does not
  contain VQZP.
* **"The same calculation"** is the same (reference name, m, sweep tolerance),
  read from the logs. The setting covering the most (target, basis) pairs is
  drawn. Other settings that exist in several bases are named on stdout; the
  count of settings found in one basis only is printed too. The plain CASSCF/CASCI
  do not depend on the setting and are drawn in every basis that has them. A basis
  with baselines but no run at the drawn setting gets a muted "no … QICAS run"
  note.
* **Untrusted runs are left out**, not drawn hollow, and named in the caption: a
  broken reference compares nothing, and would set the axis. Today that is
  `220026`. Of several sound runs of the setting in one basis, the one with the
  lowest reference energy is used, and stdout says so.
* **QICAS CASSCF is drawn only if** it differs from the plain CASSCF by more than
  1 meV somewhere. Today it never does, and the caption says so.
* **Labels.** A gap-closed label goes on the side of its point away from the
  nearest other point of that basis, with a white halo. The first render put
  "76 %" on top of the VQZP reference marker. End-of-line labels on the right
  column, a legend for all.
* **[cluster]** **Colours** come from `technique_colours` over the full step order, so a step
  has the same colour here as in the scan figures. The dataviz palette validator
  needs Node.js, which the login node does not have, so it was not re-run; the
  palette is the project's existing validated one.
* stdout prints every value against both zeros, and the gap closed.

## `qicas_report.py`

### The entropy plot (`qicas_entropy_assignment.png`)

Reworked 2026-09-02:

* **Panels ordered** reference space → m → sweep tolerance (`sort_key`), so they
  read in the same order as the inventory table. Tolerance sorts by the N of
  1e-N, i.e. conv4 before conv8.
* **Log y axis**, floor `ENTROPY_FLOOR = 1e-4`. QICAS barely moves the top of the
  distribution — all of its work is in the tail, ~3 decades down, which a linear
  axis renders as a flat smear.
* **"Before rotation" overlay**: the initial entropies, sorted descending, as a
  dashed step line. Source is `ORBITAL_ENTROPIES_INITIAL` in `*.SU2_qicas.h5`,
  falling back to the log's "Initial populations" table (they agree to the 6
  digits the log prints). Sorted *profiles* are compared, not paired per orbital:
  the rotation mixes orbitals inside the reference space, so orbital *i* before
  and after are not the same orbital.
* **The `S = 0.2` rule was removed** — no non-active orbital comes near it on the
  surviving runs. `ENTROPY_ALERT` still drives the text-report check.
* **Every rank carries two orbitals** (2026-09-15), written vertically in tiny bold
  black at the vertical middle of the panel: `bar orbital / dashed-step orbital`,
  e.g. `b3g - 3 / b3g - 4`. The first is the orbital of the bar at that entropy
  rank after rotation; the second is the orbital that held the same rank *before*
  rotation. Each is the symmetry species and the MO number within it. Sorting by
  entropy scrambles the orbital order, so without this a panel cannot be read back
  to an input file. The before-rotation names come from the log's "Initial
  populations" table, which lists the orbitals in the same order as
  `ORBITAL_ENTROPIES_INITIAL` (checked to 4e-7 on a D2h and a C1 run). A thin
  panel-coloured outline keeps the text legible. It replaced a box, which hid
  every bar top that fell in the label band. The x label spells out the format.

  The numbering is the MO index inside the symmetry block, `inactive + n + 1` —
  the number you would write into `Inactive`/`Ras2`. Irrep names are parsed from
  the log's own `Character Table` block, not hard-coded, so a run in another
  point group still labels correctly. Sanity check: on any 23-orbital run the
  eight blue bars read `ag - 10/11`, `b2u - 5/6`, `b1u - 8/9`, `b3g - 3/4`, which
  is exactly the target `(8e,8o)` row of the containment table in
  [`02_copperox_runs.md`](02_copperox_runs.md).

  Caveat worth remembering: QICAS mixes orbitals *within* an irrep, so a label
  names a slot in the rotated basis, not an orbital carried over from the SCF.
* **Info box, top right**: QICAS CASCI in eV vs CASSCF, and the DMRG wall time as
  hh:mm:ss from the module `Start`/`Stop` stamps (`module_times`). It shows only
  the DMRG time because QICAS itself used to be ≤1 s — no longer true in the
  56-orbital reference, where the minimiser reached 12 minutes (§18), so the box
  now understates those runs. `run["module_seconds"]` carries every module.

```bash
python py4qiqas/qicas_report.py Implementation_data/CopperOx/Cu2O2_*
```

Writes `qicas_report.csv`, `qicas_entropy_assignment.png` and
`qicas_cost_convergence.png` to `analysis/<basis>/<symmetry>/` (or the deepest
folder the runs passed share).

Checks it performs, and the finding each one came from:

| check | why |
|---|---|
| ~~DMRG stopped in fewer than 5 sweeps~~ | **Dropped 2026-11-02**: the references are meant to be unconverged ([above](#trust-is-decided-by-energies-only-2026-11-02)) |
| QICAS CASCI above the CASCI on SCF orbitals | 2026-11-02 — the energy test on the answer |
| a smaller m reached a lower reference energy | §3 — DMRG is variational; a violation means non-convergence |
| a larger reference space landed above a space it contains, at the same or a smaller m | §7 — the check that caught the `_LAS` failure; irrep-by-irrep containment, then the variational bound. Matched m since 2026-09-10 (§23): against a larger m it only measures m convergence |
| minimiser stopped with `max\|grad\|` above threshold | §4 — the log's `Converged` line is about `dFQI`, not the gradient |
| `N_ActEl` disagrees with the target space | §1 — the `_LAS` run silently became (10e,8o) |
| entangled or fractionally occupied orbital outside the CAS | §2 — the actual failure of the `_LAS` run |
| module return code ≠ `_RC_ALL_IS_WELL_` | §6 |
| **CASSCF active space collapsed** — more than half its orbitals within `OCCUPATION_INERT = 0.02` of 0 or 2 | §20 — the `F100` baseline converged cleanly into a poor local minimum with 6 of 8 orbitals inert. Prints the occupation table with the inert ones bracketed, and says so loudly when the collapsed step is the **baseline** every other energy is measured against |

Thresholds live at the top of the file (`ENTROPY_ALERT`, `OCCUPATION_ALERT`,
`OCCUPATION_INERT`).

The `sweeps completed` number comes from `status/sweep` in
`*.chkpfiles/*/props.h5`; it is **not** in the OpenMolcas log and is the most
important single diagnostic for the reference.

**[cluster]** **Two more things worth reading, both in the DMRG scratch directory** (which the
run directory does not keep — copy them out before scratch is cleaned):

* `*.results_state.0.h5`, group `/spectrum/iteration/<n>/results/Energy/mean/value`
  — the **per-sweep energy history**. This is what shows a sweep making things
  worse, which is the whole of finding §10.
* `*.QCMaquis.log` — the microiteration trace, including the noise parameter and
  bond dimension per sweep. It is the only place the sector collapse is visible.

## `plot_qicas_energies.py`

**Rewritten 2026-09-02, reworked 2026-09-04, split 2026-09-07.**

### It emits one figure per study, not one figure

The x axis used to be chosen *globally*: "more than one geometry → x is the
geometry". That was right while every run was `F00` and became actively
misleading the moment the geometry scan landed — 25 of 34 runs are at `F00`, so a
geometry axis stacked 74 % of the data into one unreadable column and gave the
5-point scan the rest of the canvas. There are two studies here and they do not
share an axis:

* **method study** — geometry fixed, settings walked. `qicas_energies_<geom>.png`,
  x = run, grouped by reference space, m ascending inside each group. A geometry
  needs `MIN_METHOD_RUNS = 3` runs to get one: two points is a comparison, not a
  study, and once a second scan walks the same path *every* geometry has two.
* **scan** — settings fixed, geometry walked. `qicas_energies_scan_<n>o.png`,
  **one per reference space**. Today: `scan_23o` and `scan_29o`.

`split_studies()` does the partition, keyed on `(ref_name, m, sweep_tol)`.
A run can belong to both and one does — the `F00` member of each scan is also a
point of the `F00` bond-dimension series, and it is what ties the two together.

### The scan figure

* **x is the F number itself**, not a category. The coordinate is a linear
  interpolation in 20 % steps, so the spacing is physical and a geometry with no
  run in that series shows up as the gap it is, labelled `F40 not run`, instead of
  being closed over. `scan_29o` has such a gap today.
* **Two panels.** Top: energy against the plain CASSCF *of the same geometry* —
  does QICAS reproduce CASSCF everywhere, or only where it was developed. Bottom:
  the **isomerisation profile**, every technique against its own value at the
  first geometry.
* The bottom panel is built from `raw`, the total energy, **not** from the plotted
  `energy` (which is already measured against the CASSCF of its own geometry).
  Subtracting the `F00` value of the same technique from the latter makes the
  CASSCF curve identically zero and turns every other curve into the drift of a
  gap. This was a real bug during the rework; the record of what the panel is for
  is §19.
* The profile panel is the one the reference DMRG-CI can honestly appear in: it
  is in its own 23- or 29-orbital space, so its offset from the (8e,8o) CASSCF is
  not a variational statement, but a difference between two geometries *within
  that space* is a real relative energy.
* A geometry whose **baseline CASSCF collapsed** (§20) gets its whole column
  shaded, because the zero of the top panel is not the number it claims to be
  there. `F100` is shaded today.

### Both figures

* **Colour** is the reference space in the method figures and the *technique* in
  the scan figures, where the space is constant and colour would otherwise carry
  no information. Scan lines are labelled at their right end and spread apart by
  `spread_labels()` so converging curves do not overprint.
* **A hollow marker means the run failed an energy test**, decided by
  `untrusted()`: a broken variational bound on the reference (the nested bound
  at the same or a smaller m, §23), **or** a QICAS CASCI above the CASCI on SCF
  orbitals. Not the sweep count (2026-11-02).
* **The axis is built from the trustworthy points only**, with everything above it
  in a **separate log-scaled strip across an axis break**, each point labelled.
  In the method figures a trustworthy **outlier** goes to the strip as well:
  anything above the upper quartile plus `OUTLIER_FENCE` = 3 interquartile ranges
  (floored at 1 eV). It exists because 40o m = 4 is sound at its m and 14 eV up.
  The baseline levels are never fenced out, and the scan figure, which has no
  strip, is not fenced at all.
* Names this script no longer writes (`qicas_energies.png`,
  `qicas_energies_scan.png`) are **deleted** on each run — a stale figure that
  still looks current beside freshly regenerated ones is worse than no figure.

### `untrusted()` is per-geometry

Both halves of the test — "a smaller m reached a lower energy" and "a larger
space landed above one it contains" — are statements about **one Hamiltonian**.
Until 2026-09-07 they compared every run to every other, which was harmless while
everything was `F00` and wrong the moment it was not: the `F80` reference sits
above the `F00` one because they are different molecules 1.5 eV apart, and the
whole geometry scan came out marked unconverged. The same fix was needed in
`qicas_report.py` (`cross_run_checks`, `nesting_check`, both now grouped by
`run["geometry"]`) and in `plot_qicas_vs_bonddim.py`.

## `plot_qicas_vs_bonddim.py`

**Rewritten 2026-09-02, reworked 2026-09-04.** It used to put every run on one
line labelled with the active space of the first point, so the reference spaces
were superimposed and the plot showed a "trend in m" that was really several
reference spaces interleaved.

* **One series per reference space** (colour, by `ref_name`), split further by **sweep
  tolerance** (line style: solid 1e-8, dashed 1e-4). Only points in the same
  reference space are comparable, so only those are joined.
* **The y axis is logarithmic**, and reads as *what is left of the gap*: the good
  runs sit at 0.4-1.7 eV and a collapsed reference at 57 eV, which no linear axis
  can show at once. The plain CASSCF (zero) is therefore the unreachable bottom
  of the axis, and the CASCI on SCF orbitals is drawn as the line **above which
  QICAS has bought nothing** — the 56-orbital m = 16 point is above it.
  Tick labels are written as plain numbers, not powers of ten, because the
  distinction that matters (0.4 vs 1.2 eV) is invisible in `10^0`.
* A point whose reference fails `untrusted()` is **hollow** and the segments
  touching it are faint: there is no trend to read into it.
* Bond dimension is read from the QCMaquis checkpoint
  (`parameters/max_bond_dimension`), falling back to the log, then to the
  reference parsed by `qicas_report`. **Never from the run name** — the names
  have been wrong about both m and the reference space (README).
* **One geometry per plot** (2026-09-07), the one with the most runs; the others
  are named on stdout. The gap this plots is a property of a molecule, not of the
  method alone — at m = 128 the 23-orbital reference leaves 1.66 eV at `F00` and
  3.33 eV at `F80` — so letting the scan into the series turned that one bond
  dimension into a 1.7 eV vertical smear and made the trend in m unreadable.

## `plot_qicas_timings.py`

**Added 2026-09-02.** Three wall times per run: the plain (8e,8o) CASSCF, and the
two QICAS routes (`DMRG + QICAS + CASCI`, `DMRG + QICAS + CASSCF`) that share the
whole DMRG+QICAS prefix. Setup common to both (gateway/seward/scf) is excluded.

The timings come from `qicas_report.workflow_times`, which is **not**
`module_times`: `rasscf` runs four times per workflow, so a per-module total is
meaningless. Each Start/Stop pair is attributed to the step it produced by
reading the `>>> COPY` line that follows it. Resolution is 1 s, and the step
times sum to the log's final `Timing: Wall=` for every run — that reconciliation
is the check that the attribution is right, so keep it in mind if the parser is
ever changed.

Note the `Module X spent N seconds` lines are **not** usable: OpenMolcas omits
them for any module that rounds to under a second, which is most QICAS steps.

## `compare_activeMOs.py`

Takes run directories *or individual `.h5` files* (the file form added
2026-09-02). A directory contributes all five workflow steps, so n runs give a
4n × 4n table — unreadable past two or three. Name the files to compare one step
across runs:

```bash
cd Implementation_data/CopperOx
python ../../py4qiqas/compare_activeMOs.py \
    Cu2O2_qicas_8o8e_F00_conv8_m128_218595/*.SU2_qicas_casCI.h5 \
    Cu2O2_qicas_8o8e_F00_conv8_m128_LAS_219596/*.SU2_qicas_casCI.h5 \
    Cu2O2_qicas_8o8e_F00_conv8_m128_XLAS_219702/*.SU2_qicas_casCI.h5 \
    Cu2O2_qicas_8o8e_F00_conv8_m128_XXLAS_220023/*.SU2_qicas_casCI.h5 \
    Cu2O2_qicas_8o8e_F00_conv8_m128_218595/*.no_qicas_casSCF.h5 \
    Cu2O2_qicas_8o8e_F00_conv8_m128_218595/*.no_qicas_casCI.h5 \
    -o analysis/qicas_space_vs_reference.csv
```

One QICAS CASCI per reference space, at a common m, against both baselines —
that is the comparison behind findings §11 and §14, and the one that shows the
selected active space marching towards the CASSCF one (|det S| 0.32 → 0.90) as
the reference grows. Labels come from the run's settings (m, tolerance,
reference size), not the directory name.

**Always pass `-o`.** The default name is fixed, so two different comparisons
overwrite each other.

## `nicl2_baseline_scan.py` (2026-11-06)

Plain CASCI/CASSCF baselines of the NiCl2(PH3)2 angle scan, one row per archived
run (`casscf_and_ci_runs/<basis>/<space>/<sym>/<run>/`, angle from `_ang<deg>_`).
Reports energies, per-step wall times (`qicas_report.workflow_times`), CASSCF
macro-iteration trajectory parsed from the log, SCF occupation per irrep (from
`<run>.no_qicas_scf.h5`), the fraction of the active space the CASSCF shares with
the SCF window, and Mulliken Ni d summed over active orbitals. A CASSCF point with
Ni d < 5 in its active space is drawn hollow. Natural occupations are read including Molcas's wrapped rows (> 10 orbitals per irrep); before 2026-11-17 they were cut at 10, which hit every C1 run. `sort_results.sh` reads the geometry
tag as `F<nn>` or `ang<deg>`. See `08_nicl2ph3_runs.md`.

## `nicl2_c2v_dcheck.py` (2026-11-10)

Per-irrep Ni 3d check of C2v NiCl2(PH3)2 CASSCF runs (loose or archived run dirs;
`--step casCI` for the CASCI file). Per active orbital: irrep, natural occupation and Mulliken
Ni d / Ni / Cl / P / H fraction. Per run: Ni d summed over the active space and per irrep, the
number of orbitals that are >50 % Ni d, the open shells (0.5 < n < 1.5), their C2v product
(compare with the target `Symmetry`), the inert count and convergence. Writes
`nicl2_c2v_dcheck_{runs,orbitals}.csv`. Mulliken Ni d also counts 3d' (correlating) orbitals,
so a full double-d window gives ~9-10, not 5. Since 2026-11-10 the orbitals csv also splits each
orbital's Ni d over `d_z2 d_x2y2 d_xz d_yz d_xy` (Molcas real spherical m, z = C2 axis), which
tells z2 from x2-y2 inside a1.

## `nicl2_c1_rotation.py` (2026-11-10)

`python3 nicl2_c1_rotation.py RUN_DIR... [-o OUTDIR] [--window LO HI]`. For each C1
baseline run, the weight of every SCF canonical orbital in the CASSCF active space,
w_i = sum_j <scf_i|S|cas_j>^2 (sums to the number of active orbitals). Prints the SCF
indices with w > 0.02, the fraction the target window keeps and, with `--window`, the
fraction a candidate reference window would capture. Writes `nicl2_c1_rotation.csv`
and `nicl2_c1_rotation_gaps.csv` (SCF energies in eV, one column per angle).

## `make_nicl2_base_inputs.py --space NeMo` (2026-11-10)

**[cluster]** With `--nosym` only: the C1 baseline for another (N,M), Inactive = (98-N)/2, Ras2 = M
(energy-ordered SCF slice, no ALTER). Families `<NeMo>_base_nosym` / `<NeMo>_trip_nosym`.
Long jobs go through `prep_dir/QICAS.molcas_joblist_long.slurm` (5 days, 120 GB, qos
httc_mid): `sbatch --array=0-9 --export=ALL,FAMILY=<family> prep_dir/QICAS.molcas_joblist_long.slurm`.

## `nicl2_triplet_convergence.py`

Merged C2v triplet figures for one window (`--window 16e13o|16e15o`, default 16e13o). The figures
are the energies and CASSCF convergence side by side, singlet vs lowest triplet, and (2026-11-10)
`nicl2_<win>T_C2v_casscf_scan.png`, which shows all four triplets + singlet on one axis, zero =
singlet at 180°. Run it after `nicl2_baseline_scan.py` has written every series. Wrong solutions
(Ni d < 5) are drawn hollow and never picked as the lowest triplet.

## `nicl2_c1_states.py` (2026-11-10)

C2v state label of C1 (nosym) CASSCF points, read from their open shells (0.5 < n < 1.5). Each
active orbital gets its dominant irrep and purity (`nicl2_c1_symmetry.analyse`), its Ni d share
and the split of that share over z2 / x2-y2 / xz / yz / xy. Reports the irrep product (3A1,
3B1, ...), the window distribution, the minimum purity, Ni d and E relative to `--zero <h5>`.
Writes `nicl2_c1_states.csv`.

## O2 scripts (`o2_*.py`)

For the layout they read — `Implementation_data/O2/scan_<target>_ref<ref>_m<m>[_tol<t>]/`
with each run split into `qicas/`, `dmrg/` and `casscf_casci/` — see
[`06_o2_runs.md`](06_o2_runs.md). After a batch finishes:

```
python3 py4qiqas/o2_sort_runs.py            # dry run: the plan
python3 py4qiqas/o2_sort_runs.py --apply    # move the files
python3 py4qiqas/o2_scan.py                 # every scan, each into its own analysis/
python3 py4qiqas/o2_plots.py
python3 py4qiqas/o2_cas_spaces.py           # across scans, into O2/analysis/
python3 py4qiqas/o2_window_gaps.py          # only while the jobs' scratch still exists
```

| script | what it does |
|---|---|
| `o2_layout.py` | The layout, in code. Run names `O2_qicas_<spin>[_<label>]_<geom>_<jobid>`: the optional label (from a template like `O2_qicas_singlet_m16`, starting with a letter) was added 2026-11-24 so two scans can be submitted at once. `views()` rebuilds each split run as one directory of symlinks in a temporary folder (removed at exit), so every reader below — and `qicas_report.collect` — sees the old one-directory run and needs no change. A scan without baselines borrows those of the same spin and geometry from another scan of its space, renamed to the run's own name. `jobs()`: with no arguments, one job **per scan**, so no per-scan script ever reads two scans as one. 2026-12-15: scan names carry `_ord<INITord>-<ITMOde>` when the QICAS ordering is not HYBR/HYBR (`DEFAULT_ORDER`, regex group 5); `baseline_dir()` matched borrowed baselines with the glob `O2_qicas_<spin>_<geom>_*`, which misses every labelled run (`…_act8r32m32_<geom>_…`), so labelled scans never found another scan's baseline — it now matches through `RUN`. 2026-12-16: `RUN` accepts `quintet`; **several QICAS variants per run**: `variants(text)` (tags from the `>>> COPY …qicas.h5 …qicas_<TAG>.h5` lines), `variant_log(text, tag)` (the log without the other variants' QICAS + 2 RASSCF, in the input echo and the run, file names made standard), `run_variant()`, and `view()` shows a variant run under the standard names with that cut-down log written in place of the symlink. |
| `o2_sort_runs.py` | Files finished runs from `O2/` (and any filed one level too deep) into their scan. Scan = target space from the baseline CASSCF block, m and `conv_thresh` from the DMRG block, all from the log. Skips a run whose log is not closed (still running). Keeps one baseline per space: a baseline is dropped only if its CASCI and CASSCF energies equal the kept one's to 1e-7 Eh, else kept with a warning. Stops before moving anything if a file matches no rule. 2026-11-24: the scan folder carries the reference space (`_ref<ne>e<no>o`), read from the DMRG block. Fixed 2026-09-29: it looked for an existing baseline only when the run's own scan folder already existed, so the first batch of a new scan kept all its duplicate baselines ("baseline: own" in the dry run). It now always asks `o2_layout.baseline_dir()`. 2026-11-24: knows the `<t>_(no_)qicas_casSCF_MO_diagram.png` plots the job now writes (it stopped on them before). Since 2026-11-09 `--apply` hard-links the files that go into several pieces and strips the filed `.h5` ([slim archive](#a-slim-archive-archive_slimpy-2026-11-09)). 2026-12-15: the QICAS ordering (`o2_scan` column `order`, `<initord>-<itmode>`) is part of the scan. 2026-12-16: one filing unit per (run, QICAS variant): a variant's `.qicas_<TAG>.h5` / `_qicas_<TAG>_cas*` files go to its own ordering's scan, everything shared to every scan of the run (moved once, then hard-linked); the bare `.qicas.h5` is checked byte-identical to a variant file and dropped; a variant the job never reached is skipped. After `--apply`, `archive_slim.py link --apply <scans>` re-links what `strip` (which rewrites files) unlinked. |
| `o2_scan.py` | Parses every log: `o2_scan.csv` (one row per run and step), `o2_trajectories.png`, `o2_qicas_vs_baseline.png`, and `o2_singlet_vs_triplet_{casscf,qicas_casci}.png` — the CASSCF from HF orbitals and the CASCI on QICAS orbitals, each with its own dissociation limit as zero, and the S–T gap. Prints non-converged steps, wrong charges, lost CASSCF solutions. 2026-12-16: `parse_run(run_dir, text=None)` takes a cut-down log; the two RASSCF after each QICAS are labelled `QICAS CASCI`/`QICAS CASSCF` per QICAS block; quintet spin (colour `#8a5cd1`); the gap panel shows every spin minus the triplet (S − T alone in black as before); no r_e/D note on a repulsive curve or a well < 0.1 eV; off-scale labels at least 0.3 Å apart; a QICAS CASCI > 1 eV above the lowest CASSCF at its r is hollow and left out of lines and gaps; gap lines break at left-out points. |
| `o2_plots.py` | The Cu2O2 figure set for one scan: energies (absolute and profile), timings, orbital entropies, per spin and both. Refuses runs that are not one scan (target, reference, m, tol). 2026-12-16: also `_quintet` figures and an `_all` set (S, T, Q) when the scan has a quintet; a QICAS CASCI > 1 eV above the lowest CASSCF of its run counts as off scale (`unusable()`; the quintet's lost-electron points come in runs that `spikes()` misses); the profile is anchored at the largest r where the step is usable; lines break at left-out points; > 2 off-scale points of one series get one summary label. |
| `o2_order_compare.py` | (2026-12-16) **QICAS orderings on one shared reference**: by default the three `scan_8e6o_ref12e32o_m32_tol1e-6[_ord…]` scans plus `scan_8e6o_ref12e32o_m32` (1e-8). Writes `O2/analysis/o2_order_compare.{csv,png}`: CASCI on QICAS orbitals − lowest CASSCF, and QICAS CASSCF − baseline CASSCF, per spin; points where QICAS lost active electrons (final `N_ActEl` off by > 0.5) hollow. Reads through `views` + `parse_run`. Also `o2_order_cumulative.png` (2026-12-16): cumulative distributions per ordering of the CASCI error (singlet | triplet, x to 1.6 eV) and of the QICAS steps (S + T), medians and totals in the legend. |
| `o2_cas_spaces.py` | **Across scans**, grouped by (target, m, tol, reference, QICAS ordering — added 2026-12-15, also a CSV column) (colours: palette slots 1–8; the first four scans are pinned to their 2026-09 colours by label in `PINNED`, so a new scan that sorts in between takes the next free slot and repaints nothing — 2026-11-24): CASSCF, CASCI on QICAS orbitals and CASCI on SCF orbitals of every (space, m, tol) group, and every group minus the smallest-space one. Checks the variational bound where one space contains the other (CASSCF and CASCI/SCF only). |
| **[cluster]** `o2_window_gaps.py` | SCF MO-energy gap at every window cut over the scan (findings §27 criterion). Reads `scf.h5` from the job's **scratch**, so it only works while that exists; windows read from each log. |

Design choices worth knowing:

* **Spikes and lost solutions never set an axis** (feedback: outliers off the
  scale). The CASCI − CASSCF panel of `o2_qicas_vs_baseline.png` is fixed at 0–3 eV
  (was 0–12 eV until 2026-11-24, which let the 8.8 and 11 eV spikes squash it). A point > 1 eV above the line through its neighbours is drawn hollow or
  as an edge arrow with its value, and left out of lines and S–T gaps.
* The CAS label in every title comes from the runs, never the code: until
  2026-09-24 `(8e,6o)` was hard-coded and the (12e,8o) plots said (8e,6o).
* `o2_scan.py` and `o2_plots.py` key a run by (spin, r). Two runs of one
  geometry in one call overwrite each other silently — the reason the scan, not
  the directory, is the unit.
* Regression, 2026-09-24: `o2_scan.csv` of all three scans and
  `o2_cas_spaces.csv` identical before and after the move to the split layout.

## Known rough edges

* **"The minimiser stalled … 1x the gradient threshold" can be a false alarm.**
  `report()` compares the `max|grad|` of the last row of the iteration table with
  the threshold. That row can read 1.00e-06 against 1e-06 while the log's own line
  says `Converged: max |FQI_grad| <= threshold` at 9.99e-7. `221401` shows the
  warning on both targets, and says "it stopped on |dFQI|", which is not what
  happened. Read the `Converged:` line before believing it.

* **A target space with fewer than `MIN_METHOD_RUNS` runs at a geometry gets no
  figure.** The one (16e,14o) QICAS point (`221036`, `F00`) shares `F00` with its
  baseline run only, so it is in the report and the CSV and in no plot. It will
  appear once a second (16e,14o) QICAS run lands there, or as a scan.
* **`cas_collapsed()` is "more than half inert", whatever the window size.** The
  (16e,14o) `F00` CASSCF has exactly 7 of 14, one orbital short of being shaded
  as collapsed (§24), and the `F100` one has 8 of 14 and is shaded.
* **The reference copy of a two-target run stands for no target**: passed alone
  to a script, it shows the reference and nothing else. Pass the
  `qicas_runs/<target>/…` copies.

* Fixed 2026-09-02: `plot_convergence` in `qicas_report.py` built its colour map
  with `zip(runs, palette)`, so with more than 8 runs the tail got no colour and
  the script died with a `KeyError` *after* writing the CSV and the first plot.
  The palette now cycles.
* `compare_activeMOs.py` writes to a fixed `analysis/active_mo_overlap.csv`, so
  running it on one run overwrites the table from another. Pass `-o` when
  comparing subsets.
* `run_analysis.sh` hard-codes `main_folder` at the top — edit it, or pass the
  folder as `$1`. It does **not** run `compare_activeMOs.py`; that one is manual,
  because the useful comparison is always a hand-picked subset.
* **`run_analysis.sh` reads the archive and nothing else** (2026-09-07). A run is
  data once `sort_results.sh` has filed it — that is the step that reads the
  active spaces out of the log, refuses a run that did not finish cleanly, and
  puts reference, answer and baseline where the scripts expect them. Finished
  runs still loose in the project folder are **listed and skipped**, not analysed.
  If a plot is missing a run you expected, sort it first.
* `qicas_entropy_assignment.png` is one panel per run, so at 23 runs it is a
  2 × 12 sheet ~2.5 m tall on paper. Still readable at full resolution, but pass
  a subset of run directories when you want a figure rather than a contact sheet.
* `untrusted()` is a *cross-run* test — it needs every run in one call, which is
  why `plot_qicas_vs_bonddim.py` collects all the directories before plotting
  any. Running a plot over a single run directory disables the variational half
  of it, and the point comes out solid whatever its reference did. It is also
  *per-geometry* since 2026-09-07: comparing references across geometries reports
  chemistry as a bound violation.
* The two CASCI steps write a **zero-filled** `MO_OCCUPATIONS`. Anything reading
  occupations has to drop them (`active_occupations()` does) or it will read an
  all-zero array as an empty active space and flag a collapse that is not there.
* The **geometry is not validated anywhere** in the pipeline. `group = full` makes
  the xyz file decide the irrep layout and therefore what `Ras2` means, and a run
  on a wrong geometry can still finish `_RC_ALL_IS_WELL_` (§21). Check the
  `Character Table` line of a new geometry's first run.
* `run_analysis.sh` and the Cu2O2 plot scripts do not read `Implementation_data/O2/`:
  they walk the CopperOx archive and read the geometry from an `F00` tag. O2 has
  its own `o2_*.py` scripts.
* **[cluster]** **`plot_qicas_timings.py` silently skips a run whose workflow omitted the plain
  CASSCF/CASCI steps** — it prints `no DMRG reference or no baseline CASSCF` and
  moves on. The `_80orbs` batch (`220677`-`220679`) is the first to hit this: it
  runs only three RASSCF blocks, so there is no in-run baseline to form §13's
  ×-ratio against. This is **correct behaviour, not a bug** — the ratio is
  deliberately taken against the run's *own* CASSCF so node-to-node variation
  cancels (§13), and borrowing another run's wall time would invent a number.
  The energy plots are unaffected: they borrow the archived per-geometry baseline
  through `qicas_report.run_glob`. If a batch needs a cost figure, put the two
  baseline steps back in the input (§22).

## `plot_28e32o_trajectory.py` (2026-11-30)

The (28e,32o) `28e32o_56oDS` family along F00→F100: (a) ΔE vs each series' own F100 in kcal mol⁻¹ with the
CR-CC best estimate and fp-AFQMC F00 (findings §32), (b) absolute energies. Series are the reference DMRG-CI,
the old final step (ran at m = 64), and the m = 128 / m = 256 reruns; each energy is tied to the `.h5` its
`>>> COPY` wrote, not to the run name. The failed m = 512 cold starts are left out. Writes
`analysis/ANO-RCC-VTZP/D2h/28e32o_trajectory.{png,csv}`.

2026-12-07: the hfDMRGSCF baselines are read from `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/` (still also from
loose `Cu2O2_28e32o_*_hfDMRGSCF_*/` folders). A run whose own reference ran at m = 16 (`244184`) writes the same stems
as the m = 64 family; its steps become the series `<stem>@ref16`. The reference m is the first `max_bond_dimension`
the log echoes, and only when the log has a `ref_dmrgCI` step: the `243696` reruns have none and stay in the m = 64 series.
`compare_activeMOs.py` does not recognise the `_dmrgCI_m256` / `_dmrgSCF_m256` stems (it reports "need at least two
calculations"); the overlaps of findings §33 were computed inline with the same |det(C_A S C_Bᵀ)|, per irrep.

2026-12-08: restyled (one colour + marker per method, pale/thin = m = 128 or side series, dark dashed = m = 512 warm start),
and split in two: the m = 16-reference series (`ref_dmrgCI@ref16`, `28e32o_qicas_dmrgCI_m256@ref16`) now plot only in
`28e32o_trajectory_ref16.png`, next to the m = 64 reference and QICAS m = 256 (`REF16_FIGURE`/`SHARED` constants). The CSV is unchanged.
2026-12-08: `plot_28e32o_timings.py` is split the same way: `28e32o_timings_ref16.png` holds the two references, both QICAS m = 256
series and the two QICAS routes in (b); `28e32o_timings.png` the rest. It now imports `SERIES`/`REF16_FIGURE`/`SHARED` from
`plot_28e32o_trajectory.py` (its own colour table was stale), keeps each route's hatch fixed across both figures, and fits the
log axis of (a) to the data. The CSV is unchanged.

## `plot_28e32o_timings.py` (2026-12-07)

**[cluster]** Wall times of every run on `28e32o_trajectory.png`, from the logs' `Start/Stop Module` timestamps. Each module is
tied to the file its `>>> COPY` writes, as in the trajectory plot, and runs with an m = 16 reference get `@ref16`.
(a) is the time of the step behind each energy series, log scale. (b) is the end-to-end cost per route, stacked
SCF / reference DMRG-CI / QICAS / final step: QICAS on the m = 64 reference, QICAS on the m = 16 reference, HF DMRG-SCF,
and HF DMRG-CI (`249567`) once it is filed. The m = 64 route at F20–F100 is stitched together: reference + QICAS from
`241940`-family logs and the m = 256 step from `243696`. That step was a cold start (findings / `02` notes), so its time
stands alone. Nodes and memory requests differ (1000G for the 56o runs, 300G for the 32o ones); read factors < ~1.5
as noise (§13). Writes `analysis/ANO-RCC-VTZP/D2h/28e32o_timings.{png,csv}`.
