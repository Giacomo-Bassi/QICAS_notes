# Robustness grid kit (2026-12-09)

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](../README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

This kit runs the m × sweep-cap grid of
[`09_robustness_showcase_design.md`](../09_robustness_showcase_design.md). Nothing
here has been copied to the cluster or submitted yet.

| file | goes to (cluster) | does |
|---|---|---|
| **[cluster]** `make_robgrid_inputs.py` | `py4qiqas/` | writes one input per grid point and the job lists |
| **[cluster]** `QICAS.molcas_robgrid_array.slurm` | `Implementation_data/<TREE>/prep_dir/` | runs line *i* of `joblist_<FAMILY>.txt` |
| `robgrid_collect.py` | `py4qiqas/` | reads the logs into `robgrid.csv` and draws the money plot |

## Run it

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

```bash
cd /dss/dsshome1/03/go67sec2/Projects/QICAS
python3 py4qiqas/make_robgrid_inputs.py o2    Implementation_data/O2_robgrid/prep_dir
python3 py4qiqas/make_robgrid_inputs.py cu2o2 Implementation_data/CopperOx_robgrid/prep_dir
cp <kit>/QICAS.molcas_robgrid_array.slurm Implementation_data/O2_robgrid/prep_dir/
cd Implementation_data/O2_robgrid/prep_dir
# smoke test first: one capped point and one random-start triplet (see "Open risks")
sbatch --array=0 --export=ALL,TREE=O2_robgrid,FAMILY=o2_anchor QICAS.molcas_robgrid_array.slurm
#   then the full families: the generator prints each sbatch line
```

| family | runs | what |
|---|---|---|
| `o2_anchor` | 6 | m128, tol 1e-10, uncapped; 3 r × 2 spins |
| `o2_grid` | 180 | m ∈ {4,8,16,32,64} × cap ∈ {1,2,4,8,16,∞} × 3 r × 2 spins |
| `o2_rnd` | 60 | caps 1 and 2 with a random start |
| **[cluster]** `cu2o2_36o` | 42 | 2 anchors + m ∈ {4…64} × cap ∈ {1,2,4,∞} × {F00, F100}; needs `--mem=230000` |

Afterwards, run `python3 py4qiqas/robgrid_collect.py <out> Implementation_data/O2_robgrid Implementation_data/CopperOx_robgrid`.

## Decisions taken while building it

* **Own trees, `O2_robgrid/` and `CopperOx_robgrid/`.** `o2_sort_runs.py` keys a
  scan on (target, m, `conv_thresh`) and `qicas_report.split_studies` on
  (ref, m, sweep_tol). Every capped point shares `conv_thresh = 1e-12`, so
  both would merge the caps. A separate tree with its own reader leaves both
  tools untouched. The design's "add the cap to `o2_sort_runs.py`" item is not
  needed any more.
* **Job names carry the grid point:** `O2rg_<spin>_<r>_m<m>_nsw<n>[_rnd]`,
  `O2rg_<spin>_<r>_anchor`, `Cu2O2rg_<F>_36o_…`. The collector parses these
  names. The sweeps a run actually did are read from the QCMaquis log.
* **Start guess.** Every O2 run and every Cu2O2 36o run so far started from the
  **HF determinant**: the log says `Start guess in warm-up sweep: Single
  determinant`, which `SOCC` sets. Only the early Cu2O2 runs without `SOCC` used
  `Random numbers (default)`. So the second arm is "omit `SOCC`", which this
  build has already run, and no QCMaquis option name needs checking.
* **Baselines stay in every input.** They take seconds for these targets, and
  they make each run self-contained. The collector also fills a missing
  baseline from any run with the same key.
* **Templates** are the input echoes of `O2_qicas_*_222566`-family runs
  (`scan_12e8o_ref12e32o_m8`; the triplet has `QUNE` in the QICAS CASSCF) and of
  `Cu2O2_F00_36o_m16_tol2_231066`. Generated inputs diff clean against them; the
  only differences are the DMRG settings, `SOCC`, the geometry, and an explicit
  `COPY` of the Cu2O2 xyz (the grid runs from its own tree).
* **Job order.** Each family lists its most expensive jobs first (largest
  m × cap) so they do not run last. QICAS runs at its default `ITER` (1000, as
  the log reports).

## Open risks (check them on the smoke test)

* **A random start for the triplet** has never been run. Check that
  `O2rg_triplet_*_rnd` gives S = 1 (the SU2 code takes the spin from
  `Spin = 3`).
* **`nsweeps = 1`** is all warm-up: noise 0.01 is still on in sweep 0. That is
  part of what "1 sweep" means here; do not compare it with a noise-free sweep.
* **[cluster]** **Cu2O2 memory:** the 36o batch peaked at ~173 GB. The array script defaults
  to 50 GB, so the `--mem=230000` on the command line is required.

## Tested

The collector was run on a stand-in tree of real archived logs, renamed: O2
m32/1e-8 as anchors, m8/1e-8 and m32/1e-2 as grid points; Cu2O2 36o m64 as
anchor, m8/16/32 as grid points. It reproduces the known numbers: the 8.6 eV
1.60 Å triplet spike, and for Cu2O2 F00 (16e,14o) dE_QC = 0.10 eV at
dE_ref = 1.5 eV.
