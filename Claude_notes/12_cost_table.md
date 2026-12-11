# Cost table: DMRG-CI + QICAS + CASCI against CASSCF (O2 and Cu2O2)

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Built 2026-12-11. This is the first step toward a more complete and accurate cost table
for `\paragraph*{Calibrated.}` (Sec. "Computational cost" of
`LaTeX_projects/QICAS_implementation_paper/main.tex`).

**Source.** Read from every finished run log in `calc_result/Implementation_data_08Dec2026`
and `…_27Nov2026` (CopperOx and O2; duplicates by file name read once), by
`session_tools_2026-12-11/cost_table.py`:

```bash
cd calc_result
python ../Claude_notes/session_tools_2026-12-11/cost_table.py ../Claude_notes/session_tools_2026-12-11/cost \
       Implementation_data_08Dec2026 Implementation_data_27Nov2026
```

It writes `cost_runs.csv` (one row per run and target, every step time, log path) and
`cost_summary.csv` (the groups below, with per-step medians: `t_dmrg_med`,
`t_qicas_med`, `t_ci_med`).

**Definitions.**
* Each step's time is the wall time between its `Start Module` and `Stop Module`
  timestamps (1 s resolution). The step is identified by the `>>> COPY` line that
  follows it, as in `qicas_report.workflow_times`. Setup (gateway, seward, SCF) is
  left out of both columns.
* **Route** = reference DMRG-CI (sweeps + 2-RDM) + `&QICAS` + CASCI on the QICAS
  orbitals in the target space. For (28e,32o) the CASCI is a DMRG-CI at m = 256.
* **[cluster]** **CASSCF** = plain CASSCF on HF orbitals in the same target space. For (28e,32o)
  it is DMRG-SCF at m = 256. **own baseline** counts the runs that computed it in the same
  job. The others borrow the median baseline of the same system, basis, symmetry,
  target, geometry and spin from other jobs, so their ratio mixes two nodes.
* **DMRG share** = reference DMRG-CI / route, median.
* Times are median [min–max] over the runs (geometries, and both spins for O2).
  "N" counts runs, "pts" distinct geometry/spin points when it differs.

**Left out** (kept in `cost_runs.csv`): every m = 512 reference (they stopped after 1–4
sweeps; findings §3, §9, §10); the `dmrg512` (28e,32o) runs and the m128 (28e,32o)
baselines; `220393`'s second target, which came out (6e,8o); the old `14o16e` inputs,
which came out (8e,14o). Runs with any return code other than `_RC_ALL_IS_WELL_` are
not read at all (e.g. O2 `222556`, the (20e,18o) QICAS CASSCFs stopped by hand, the
20 killed (40e,60o) jobs).

**Caveats for the paper.**
* **[cluster]** **For the paper's discussion (see `10_paper_methods_open_points.md`, cost-table section):** wall times vary between nodes by up to ~2.4× (the same (8e,8o) CASSCF takes 7–19 s, findings §13). 27 of the 76 groups have no in-job CASSCF and 2 have one for only some runs. Their ratios mix two nodes. These are mostly the large-target groups ((20e,18o), (28e,32o), (16e,14o) on 36o/42o/60o/62o, (8e,8o) on 80o).
* **[cluster]** Wall times are not comparable across batches: the same (8e,8o) CASSCF takes 6–29 s
  depending on the node (findings §13). The ratio against a run's *own* baseline is
  the robust number, so prefer the rows where own baseline = N.
* Cu2O2 (16e,14o) on (28e,29o) pools the in-plane `29o` and out-of-plane `29oop`
  references and the A, B1 and B2 target windows (findings §29). They are the same
  sizes, and B1/B2 carry their own baselines.
* Cu2O2 (28e,32o) at m64 has only F00 (`243708`). F20–F100 went through the
  `qicasDMRG_m512` restart chain and are not a cold route.
* (40e,60o): only 4 of the 24 jobs finished (`02_copperox_runs.md`).
* O2 (12e,26o) references were capped at 5 sweeps. The tol 1e-2 and 1e-4 references
  stop after 1–6 sweeps, which is why they are cheap (`06_o2_runs.md` item 10).
* Check against the paper's text: for Cu2O2 (8e,8o), VTZP/D2h, m ≤ 50, the
  route/CASSCF ratio spans **18–3588**. That is the "18 and 3600" of
  `\paragraph*{Calibrated.}`. From (16e,14o) up, the route is at or below the CASSCF
  for small references (0.4–2), and 0.1 for (20e,18o).

### Cu2O2, target (8e,8o)

| basis / sym | ref space | m | tol | N | DMRG-CI + QICAS + CASCI | DMRG share | CASSCF (HF orbitals) | own baseline | route / CASSCF |
|---|---|---|---|---|---|---|---|---|---|
| VTZP / D2h | (22e,23o) | 50 | 1e-4 | 1 | 2.4 min | 99 % | 8 s | 1/1 | 18 |
| VTZP / D2h | (22e,23o) | 128 | 1e-4 | 1 | 4.4 min | 97 % | 14 s | 1/1 | 19 |
| VTZP / D2h | (22e,23o) | 512 | 1e-4 | 1 | 8.4 min | 99 % | 15 s | 1/1 | 34 |
| VTZP / D2h | (22e,23o) | 128 | 1e-8 | 6 | 5.6 min [5.2 min–8.9 min] | 99 % | 16 s [8 s–20 s] | 6/6 | 23 [17–67] |
| VTZP / D2h | (22e,23o) | 512 | 1e-8 | 1 | 6.4 min | 98 % | 16 s | 1/1 | 24 |
| VTZP / D2h | (28e,29o) | 16 | 1e-8 | 1 | 5.8 min | 99 % | 8 s | 0/1 | 43 |
| VTZP / D2h | (28e,29o) | 32 | 1e-8 | 1 | 11 min | 100 % | 7 s | 1/1 | 93 |
| VTZP / D2h | (28e,29o) | 50 | 1e-8 | 1 | 8.0 min | 99 % | 8 s | 1/1 | 60 |
| VTZP / D2h | (28e,29o) | 128 | 1e-8 | 6 | 26 min [17 min–63 min] | 100 % | 11 s [8 s–22 s] | 6/6 | 123 [87–375] |
| VTZP / D2h | (28e,29o) | 256 | 1e-8 | 1 | 48 min | 100 % | 8 s | 1/1 | 364 |
| VTZP / D2h | (28e,29o) | 512 | 1e-8 | 1 | 21 min | 100 % | 14 s | 1/1 | 89 |
| VTZP / D2h | (28e,36o) | 8 | 1e-2 | 6 | 10 min [9.0 min–13 min] | 98 % | 13 s [8 s–29 s] | 6/6 | 47 [27–84] |
| VTZP / D2h | (28e,36o) | 16 | 1e-2 | 6 | 12 min [11 min–13 min] | 97 % | 12 s [8 s–19 s] | 6/6 | 66 [33–93] |
| VTZP / D2h | (28e,36o) | 32 | 1e-2 | 6 | 9.4 min [8.8 min–12 min] | 98 % | 12 s [8 s–19 s] | 0/6 | 49 [28–90] |
| VTZP / D2h | (28e,36o) | 64 | 1e-2 | 6 | 9.9 min [9.8 min–14 min] | 98 % | 12 s [8 s–19 s] | 0/6 | 51 [31–108] |
| VTZP / D2h | (30e,40o) | 4 | 1e-8 | 1 | 14 min | 93 % | 8 s | 1/1 | 104 |
| VTZP / D2h | (30e,40o) | 8 | 1e-8 | 1 | 15 min | 94 % | 8 s | 1/1 | 114 |
| VTZP / D2h | (30e,40o) | 16 | 1e-8 | 1 | 23 min | 97 % | 8 s | 1/1 | 176 |
| VTZP / D2h | (30e,40o) | 32 | 1e-8 | 1 | 22 min | 99 % | 7 s | 1/1 | 188 |
| VTZP / D2h | (30e,40o) | 50 | 1e-8 | 1 | 33 min | 99 % | 9 s | 1/1 | 219 |
| VTZP / D2h | (30e,40o) | 128 | 1e-8 | 1 | 3.1 h | 100 % | 10 s | 1/1 | 1123 |
| VTZP / D2h | (30e,40o) | 512 | 1e-8 | 1 | 85 min | 99 % | 8 s | 1/1 | 639 |
| VTZP / D2h | (30e,56o) | 16 | 1e-8 | 2 (1 pts) | 63 min [49 min–77 min] | 89 % | 8 s [8 s–9 s] | 1/2 | 441 [370–512] |
| VTZP / D2h | (30e,56o) | 32 | 1e-8 | 1 | 74 min | 89 % | 8 s | 1/1 | 552 |
| VTZP / D2h | (30e,56o) | 50 | 1e-8 | 1 | 2.1 h | 98 % | 9 s | 1/1 | 856 |
| VTZP / D2h | (30e,56o) | 64 | 1e-8 | 6 | 2.9 h [101 min–4.2 h] | 98 % | 12 s [7 s–27 s] | 6/6 | 965 [419–1371] |
| VTZP / D2h | (30e,56o) | 128 | 1e-8 | 1 | 7.6 h | 99 % | 6 s | 1/1 | 4569 |
| VTZP / D2h | (30e,56o) | 256 | 1e-8 | 1 | 13.3 h | 100 % | 6 s | 1/1 | 7957 |
| VTZP / D2h | (32e,80o) | 16 | 1e-8 | 6 | 3.5 h [3.0 h–5.2 h] | 76 % | 12 s [8 s–19 s] | 0/6 | 1219 [647–1610] |
| VTZP / D2h | (32e,80o) | 32 | 1e-8 | 1 | 8.0 h | 87 % | 8 s | 0/1 | 3588 |
| VTZP / D2h | (32e,80o) | 64 | 1e-8 | 1 | 5.9 h | 89 % | 8 s | 0/1 | 2668 |
| VTZP / D2h | (32e,80o) | 128 | 1e-8 | 1 | 49.0 h | 99 % | 8 s | 0/1 | 22050 |
| VTZP / C1 | (32e,48o) | 16 | 1e-8 | 6 | 43 min [25 min–59 min] | 89 % | 3.3 min [2.7 min–18 min] | 6/6 | 10 [2.2–20] |
| VTZP / C1 | (28e,62o) | 64 | 1e-8 | 6 | 10.5 h [5.3 h–19.1 h] | 98 % | 3.3 min [2.7 min–18 min] | 0/6 | 133 [21–297] |
| VQZP / D2h | (30e,56o) | 16 | 1e-8 | 1 | 42 min | 92 % | 30 s | 0/1 | 84 |
| large / D2h | (30e,56o) | 16 | 1e-8 | 1 | 53 min | 80 % | 55 s | 1/1 | 58 |

### Cu2O2, target (16e,14o)

| basis / sym | ref space | m | tol | N | DMRG-CI + QICAS + CASCI | DMRG share | CASSCF (HF orbitals) | own baseline | route / CASSCF |
|---|---|---|---|---|---|---|---|---|---|
| VTZP / D2h | (28e,29o) | 8 | 1e-2 | 12 (6 pts) | 6.6 min [5.4 min–7.3 min] | 77 % | 15 min [8.4 min–28 min] | 12/12 | 0.44 [0.22–0.85] |
| VTZP / D2h | (28e,29o) | 16 | 1e-2 | 18 (6 pts) | 6.7 min [5.2 min–7.7 min] | 79 % | 12 min [4.3 min–29 min] | 18/18 | 0.50 [0.21–1.4] |
| VTZP / D2h | (28e,29o) | 32 | 1e-2 | 12 (6 pts) | 6.5 min [5.6 min–8.1 min] | 79 % | 15 min [8.4 min–24 min] | 12/12 | 0.48 [0.23–0.82] |
| VTZP / D2h | (28e,29o) | 16 | 1e-8 | 7 (6 pts) | 7.4 min [7.1 min–8.4 min] | 80 % | 12 min [8.5 min–31 min] | 6/7 | 0.62 [0.23–0.84] |
| VTZP / D2h | (28e,36o) | 8 | 1e-2 | 6 | 13 min [11 min–26 min] | 80 % | 15 min [11 min–96 min] | 6/6 | 0.87 [0.27–1.0] |
| VTZP / D2h | (28e,36o) | 16 | 1e-2 | 6 | 14 min [12 min–16 min] | 82 % | 15 min [8.5 min–26 min] | 6/6 | 0.99 [0.50–1.4] |
| VTZP / D2h | (28e,36o) | 32 | 1e-2 | 6 | 11 min [10 min–15 min] | 81 % | 13 min [8.5 min–25 min] | 0/6 | 0.91 [0.45–1.7] |
| VTZP / D2h | (28e,36o) | 64 | 1e-2 | 6 | 12 min [11 min–26 min] | 82 % | 13 min [8.5 min–25 min] | 0/6 | 0.97 [0.47–2.3] |
| VTZP / D2h | (36e,42o) | 8 | 1e-2 | 6 | 25 min [24 min–25 min] | 86 % | 13 min [8.5 min–25 min] | 0/6 | 1.9 [1.0–2.8] |
| VTZP / D2h | (36e,42o) | 16 | 1e-2 | 6 | 25 min [23 min–25 min] | 86 % | 13 min [8.5 min–25 min] | 0/6 | 1.9 [1.0–2.7] |
| VTZP / D2h | (36e,42o) | 32 | 1e-2 | 6 | 25 min [23 min–26 min] | 89 % | 13 min [8.5 min–25 min] | 0/6 | 1.9 [1.0–2.9] |
| VTZP / D2h | (36e,42o) | 64 | 1e-2 | 6 | 25 min [25 min–26 min] | 89 % | 13 min [8.5 min–25 min] | 0/6 | 1.9 [1.0–2.9] |
| VTZP / D2h | (40e,60o) | 8 | 1e-2 | 1 | 99 min | 90 % | 8.5 min | 0/1 | 12 |
| VTZP / D2h | (40e,60o) | 64 | 1e-2 | 3 | 114 min [103 min–115 min] | 86 % | 15 min [12 min–25 min] | 0/3 | 7.6 [4.2–9.7] |
| VTZP / C1 | (32e,48o) | 16 | 1e-8 | 6 | 48 min [32 min–64 min] | 80 % | 104 min [76 min–2.7 h] | 6/6 | 0.51 [0.30–0.74] |
| VTZP / C1 | (28e,62o) | 64 | 1e-8 | 6 | 10.7 h [5.4 h–19.4 h] | 96 % | 104 min [76 min–2.7 h] | 0/6 | 6.3 [2.1–15] |
| VQZP / D2h | (30e,56o) | 16 | 1e-8 | 1 | 44 min | 86 % | 9.2 min | 0/1 | 4.8 |
| large / D2h | (30e,56o) | 16 | 1e-8 | 1 | 59 min | 71 % | 13 min | 1/1 | 4.5 |

### Cu2O2, target (20e,18o)

| basis / sym | ref space | m | tol | N | DMRG-CI + QICAS + CASCI | DMRG share | CASSCF (HF orbitals) | own baseline | route / CASSCF |
|---|---|---|---|---|---|---|---|---|---|
| VTZP / D2h | (36e,42o) | 8 | 1e-2 | 6 | 3.8 h [3.4 h–12.8 h] | 9 % | 39.3 h [26.5 h–77.2 h] | 0/6 | 0.11 [0.05–0.17] |
| VTZP / D2h | (36e,42o) | 16 | 1e-2 | 6 | 3.5 h [3.3 h–3.8 h] | 10 % | 39.3 h [26.5 h–77.2 h] | 0/6 | 0.09 [0.05–0.13] |
| VTZP / D2h | (36e,42o) | 32 | 1e-2 | 6 | 3.6 h [3.2 h–4.2 h] | 10 % | 39.3 h [26.5 h–77.2 h] | 0/6 | 0.08 [0.04–0.14] |
| VTZP / D2h | (36e,42o) | 64 | 1e-2 | 6 | 3.6 h [3.4 h–4.1 h] | 10 % | 39.3 h [26.5 h–77.2 h] | 0/6 | 0.09 [0.05–0.13] |
| VTZP / D2h | (40e,60o) | 8 | 1e-2 | 1 | 5.9 h | 25 % | 32.0 h | 0/1 | 0.18 |
| VTZP / D2h | (40e,60o) | 64 | 1e-2 | 3 | 5.2 h [4.8 h–5.5 h] | 32 % | 42.2 h [26.5 h–76.5 h] | 0/3 | 0.11 [0.07–0.21] |

### Cu2O2, target (28e,32o)

| basis / sym | ref space | m | tol | N | DMRG-CI + QICAS + DMRG-CI m256 | DMRG share | DMRG-SCF m256 (HF orbitals) | own baseline | route / DMRG-SCF m256 |
|---|---|---|---|---|---|---|---|---|---|
| VTZP / D2h | (28e,56o) | 16 | 1e-2 | 6 | 113 min [105 min–3.0 h] | 37 % | 6.1 h [4.6 h–12.5 h] | 0/6 | 0.31 [0.14–0.64] |
| VTZP / D2h | (28e,56o) | 64 | 1e-2 | 1 | 114 min | 40 % | 5.0 h | 0/1 | 0.38 |

### O2, target (8e,6o)

| basis / sym | ref space | m | tol | N | DMRG-CI + QICAS + CASCI | DMRG share | CASSCF (HF orbitals) | own baseline | route / CASSCF |
|---|---|---|---|---|---|---|---|---|---|
| VTZP / C1 | (12e,32o) | 16 | 1e-8 | 60 | 9.6 min [3.2 min–41 min] | 97 % | 5 s [1 s–13 s] | 60/60 | 136 [36–954] |
| VTZP / C1 | (12e,32o) | 32 | 1e-8 | 61 (60 pts) | 16 min [3.6 min–65 min] | 100 % | 2 s [1 s–13 s] | 61/61 | 427 [58–3922] |

### O2, target (12e,8o)

| basis / sym | ref space | m | tol | N | DMRG-CI + QICAS + CASCI | DMRG share | CASSCF (HF orbitals) | own baseline | route / CASSCF |
|---|---|---|---|---|---|---|---|---|---|
| VTZP / C1 | (12e,26o) | 8 | 1e-2 | 30 | 104 s [82 s–2.6 min] | 96 % | 5 s [2 s–12 s] | 30/30 | 20 [9.1–60] |
| VTZP / C1 | (12e,26o) | 16 | 1e-2 | 60 | 2.0 min [84 s–2.8 min] | 95 % | 11 s [2 s–20 s] | 60/60 | 11 [5.5–47] |
| VTZP / C1 | (12e,26o) | 32 | 1e-2 | 60 | 2.6 min [98 s–3.7 min] | 95 % | 12 s [2 s–22 s] | 60/60 | 14 [6.5–63] |
| VTZP / C1 | (12e,26o) | 8 | 1e-4 | 30 | 77 s [67 s–95 s] | 97 % | 2 s [2 s–9 s] | 30/30 | 35 [9.0–40] |
| VTZP / C1 | (12e,32o) | 32 | 1e-2 | 60 | 4.3 min [2.9 min–8.5 min] | 93 % | 3 s [2 s–28 s] | 60/60 | 71 [10–136] |
| VTZP / C1 | (12e,32o) | 4 | 1e-4 | 60 | 2.6 min [2.1 min–4.3 min] | 97 % | 4 s [2 s–22 s] | 60/60 | 43 [11–86] |
| VTZP / C1 | (12e,32o) | 8 | 1e-4 | 60 | 3.2 min [2.4 min–6.5 min] | 98 % | 4 s [2 s–21 s] | 60/60 | 49 [11–98] |
| VTZP / C1 | (12e,32o) | 4 | 1e-8 | 60 | 3.1 min [2.2 min–10 min] | 98 % | 4 s [2 s–19 s] | 60/60 | 45 [11–109] |
| VTZP / C1 | (12e,32o) | 8 | 1e-8 | 60 (59 pts) | 3.9 min [2.3 min–26 min] | 95 % | 3 s [2 s–26 s] | 60/60 | 80 [12–521] |
| VTZP / C1 | (12e,32o) | 16 | 1e-8 | 60 | 8.0 min [2.9 min–25 min] | 99 % | 4 s [2 s–22 s] | 60/60 | 129 [18–504] |
| VTZP / C1 | (12e,32o) | 32 | 1e-8 | 61 (60 pts) | 15 min [4.6 min–45 min] | 98 % | 3 s [2 s–23 s] | 61/61 | 184 [34–1350] |
| VTZP / C1 | (16e,32o) | 8 | 1e-1 | 60 | 4.2 min [3.1 min–5.1 min] | 99 % | 3 s [2 s–8 s] | 60/60 | 86 [35–144] |

## Per-term calibration against the single-c₀ model (2026-12-11, revised the same day)

Scripts: `session_tools_2026-12-11/fit_terms.py` (per-run model terms → `fit_terms_runs.csv`)
and `analyze_terms.py` (fits, full output in `analyze_terms_output.txt`). Fit set: 106
(run, target) pairs of Cu2O2 VTZP/D2h (N = 178) whose CASSCF ran in the same job: 46
(8e,8o) and 60 (16e,14o). m = 512 is excluded.

**The K's are counted, not fitted.** They are free parameters of each calculation, so a
fitted prefactor must not absorb differences in them. Each one is read per run:

| K | source |
|---|---|
| K_mac | `Convergence after N iterations` of the CASSCF |
| K_CI (Davidson iterations), separately for CASSCF and CASCI | `Nr of preliminary CI iterations` + the `CI iter` column of the RASSCF table |
| K_sw (sweeps actually done) | `dmrg_sweeps` in `qicas_report.csv`, `sweeps` in `o2_scan.csv` |
| K_Q | the QICAS minimiser table |

The CI size is the determinant count the log prints (`Number of determinants`, with
symmetry). In D2h it is 0.25 × the no-symmetry binomial for both targets. Only
per-operation prefactors are fitted:

    t_CASSCF = a K_mac N⁴o + b K_CI^SCF o⁴ N_det
    t_CASCI  = a       N⁴o + b K_CI^CI  o⁴ N_det        (same a, b)
    t_DMRG   = a [N⁴o′ + c₀ o′⁴ + c_sw K_sw (o′³m³ + o′⁴m²) + c_rdm o′⁴m³]
    t_QICAS  = a k_Q K_Q o′⁵

**What the single-c₀ model of the paper does.** It fixes K_mac = 30, K_CI = 20, K_sw = 10 and K_Q = 300,
uses the CASSCF as the time unit, and puts the whole remaining difference into c₀·o′⁴. So c₀
also absorbs the differences in sweep, Davidson and macro-iteration counts. On the (8e,8o) m ≤ 50
runs this reproduces the paper (median 1.2×10⁷, range 4×10⁶–3.3×10⁷; paper 0.8–3.3×10⁷). With the (16e,14o) CASSCF as unit the
same fit gives ~1.2×10⁸, so it does not transfer to larger targets.

**Fitted prefactors** (a = 7.6×10⁻¹¹ s per N⁴o operation):

| term | fitted | fit quality |
|---|---|---|
| CI, per Davidson iteration | b/a = **0.51** per o⁴·N_det operation | one (a, b) fits the (16e,14o) CASSCF and CASCI (measured/fit 0.90 and 1.06) and the (8e,8o) CASSCF (0.87). The (8e,8o) CASCI takes 3 s and sits 3.3× above the fit: that is fixed per-call overhead, not operations |
| DMRG, fixed (Hamiltonian terms + 2-RDM elements) | c₀ = **5.6×10⁶** | — |
| DMRG, per sweep | c_sw = **5.4** | — |
| DMRG, 2-RDM m³ part | c_rdm = 0.075 | the three terms together fit o′ = 23–56, m = 4–256 within 0.6–1.8×, including m = 128–256. The earlier "c₀ grows from m = 64" was the sweep count, not c₀ |
| QICAS | k_Q = **18** per K_Q·o′⁵ | flat in o′ |

**The extra CASCI factor λ ≈ 3.5 of the first version is gone. It was a K, not a
prefactor:** a cold CASCI needs 18 Davidson iterations for (16e,14o) and 10 for (8e,8o),
while a CASSCF macro-iteration needs 6.4 and 3.7. Medians of the measured K's:

| target | K_mac | Davidson / CASSCF iteration | Davidson / CASCI |
|---|---|---|---|
| (8e,8o) | 15 | 3.7 | 10 |
| (16e,14o) | 35 | 6.4 | 18 |

**Check against the measured ratios** (CASSCF / route, own CASSCF, each run's own K's):

| target | ref | m | measured | paper single-c₀ | per-term |
|---|---|---|---|---|---|
| (8e,8o) | 23o–56o | 4–256 | 1×10⁻⁴–0.056 | within ~2× for m ≤ 64, up to 7× off at m = 128–256 | within ~2.5× everywhere |
| (16e,14o) | (28e,29o) | 8/16/32 | **2.25 / 1.99 / 2.07** | 11.8 | 2.25 / 1.99 / 2.25 |
| (16e,14o) | (28e,36o) | 8/16 | **1.16 / 1.02** | 6.5 | 1.02 / 1.02 |

**[cluster]** The (20e,18o) runs have no CASSCF in the same job and no Davidson counts for their
CASSCF here, so they are not in the fit. Their measured ratio is 9–12 on (36e,42o) and 5.5–8.7 on (40e,60o), on another node.
That is consistent with the bound below, and far from the paper's ~30.

**tab:scaling recomputed** (N = 178, D2h, N_det = 0.25 × binomial). The K's are inputs: K_mac 30, K_sw 10, K_Q 300
as in the paper, and the Davidson counts measured on (16e,14o): 6.4 per CASSCF iteration, 18 per CASCI.

| o′ | m | (8,8) | (12,12) | (14,14) | (16,16) | (20,20) |
|---|---|---|---|---|---|---|
| 29 | 8–32 | 0.06 | 0.19 | 2.2 | 9.2 | 11 |
| 29 | 128 | 0.03 | 0.10 | 1.3 | 8.2 | 11 |
| 29 | 512 | 0.001 | 0.004 | 0.06 | 1.2 | 10 |
| 56 | 8–32 | 0.004 | 0.014 | 0.19 | 3.2 | 11 |
| 56 | 128 | 0.003 | 0.009 | 0.13 | 2.3 | 11 |
| 56 | 512 | 2e-4 | 5e-4 | 0.007 | 0.16 | 9.5 |
| 80 | 8–32 | 0.001 | 0.003 | 0.05 | 0.97 | 10 |
| 80 | 128 | 7e-4 | 0.002 | 0.03 | 0.71 | 10 |
| 80 | 512 | 5e-5 | 2e-4 | 0.002 | 0.05 | 7.6 |

(paper, for comparison: (14,14) at o′ = 29 is 14, (16,16) is 29, (20,20) is 30.)

What changes in the text:
* **The bound is a ratio of K's**: C_CASSCF/C_QICAS-CAS → K_mac·K_CI^SCF/K_CI^CASCI = 30 × 6.4/18 ≈ **11**,
  not K_mac. All three are free parameters of the calculations, so the bound should be written with them.
* Break-even: **(14e,14o) for o′ ≤ 29, (16e,16o) up to o′ ≈ 80**; (12e,12o) does not break even.
* c₀ = 5.6×10⁶ in units of one N⁴o transformation operation, with the sweep term kept separate.
  It is not given in "CASSCF operations", whose size depends on the target.
* The CI term per Davidson iteration is ~0.5 of a transformation operation per o⁴·N_det. N_det here is the
  symmetry-reduced count, so with K_CI counted the old "K_CI = 20" was ~40× too high in these units.

**Limits.**
* Fitted on Cu2O2 VTZP/D2h only. The C1 Cu2O2 runs are 4–6× slower for both targets alike. O2
  (N = 60) is dominated by fixed per-module overhead and cannot calibrate prefactors.
* The CI cost per Davidson iteration is taken as o⁴·N_det, as in the model. With two targets
  the exponent is not tested independently.
* Fixed per-call overhead (a few s) is not modelled. It matters only for second-scale steps.
* The table uses the Davidson counts of (16e,14o) for every target. Larger targets probably need somewhat more.

### How the parameters moved, and their spread (2026-12-11)

Spread = 10–90 % range of the value implied by each run on its own, as the ratio p90/p10. Cu2O2 VTZP/D2h, own CASSCF.

| parameter | paper single-c₀ | first per-term (K_CI, K_sw not counted) | per-term, all K's counted |
|---|---|---|---|
| unit a (s per N⁴o op) | — (CASSCF of each run) | 6.5×10⁻¹¹ | 7.6×10⁻¹¹ |
| c₀ | 1.2×10⁷; ×4.0 on its own (8e,8o) m ≤ 50 set, **×18 over all runs** (min–max ×98) | 7.3×10⁶; ×4.3 over all m (×1.4 for m ≤ 32) | 6.2×10⁶; **×2.4** over all m (×1.4 for m ≤ 32). Sweeps are a separate term, c_sw = 5.4 |
| DMRG model, measured/fit | — | ×4.3 | **×1.9** (median 1.10, min–max ×4) |
| CI prefactor | K_CI = 20 per o⁴·D (no symmetry) | 0.87 per o⁴·D, Davidson count hidden inside | **0.51 per o⁴·N_det per Davidson iteration**. From (16e,14o) alone: CASSCF 0.45, CASCI 0.53, each ×1.6 |
| CASCI factor λ | none | 3.1 for (16e,14o), 4.0 for (8e,8o) | **removed**: it is the Davidson ratio, 18/6.4 and 10/3.7 |
| CASSCF, measured/fit | — | (16e,14o) ×1.4, (8e,8o) ×2.0 | (16e,14o) ×1.5, (8e,8o) ×2.0 |
| CASCI, measured/fit | — | through λ | (16e,14o) ×1.6. (8e,8o) is 3.3× high: overhead on a 3 s step |
| k_Q | (in c₀) | 21 | 18 (×2.1; definition unchanged) |

Consistency: 0.87 per o⁴·D ÷ 0.25 (N_det/D in D2h) ÷ 6.4 Davidson per iteration = 0.54, which is the new 0.51. The new CI
prefactor is the old one with the symmetry and Davidson factors taken out.

The CI prefactor is fixed by (16e,14o) only. In (8e,8o) the transformation is >95 % of each iteration, so the CI
remainder there (b/a ≈ 170–400) is overhead, not a measurement.
