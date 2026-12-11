# Showcase design: QICAS + CASCI is robust to a poorly converged DMRG reference

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Written 2026-12-09. The model is the paper figure
`QICAS_implementation_paper/Figures/Cu2O2_F00_D2H_Ref_space_comparison/qicas_energies_8e8o_F00.pdf`:
reference space × bond dimension on the x axis, energy relative to the plain
CASSCF on the y axis, diamonds for the reference DMRG-CI and circles for the QICAS
CASCI. That figure varies m and the reference space, but it never varies
**how converged** the reference is at a fixed m. That knob is what the robustness
claim is about, so this design controls it directly.

## The claim, and the two numbers that test it

> The CASCI on QICAS orbitals barely moves while the reference DMRG-CI energy is
> off by eV, down to a reference that is far from converged. It breaks down only
> below a threshold, and that threshold is identifiable.

For every grid point *g* (bond dimension m, sweep count n) at one geometry and
spin, against an anchor *a* (a converged reference at large m):

* `ΔE_ref(g)   = E_refDMRG(g)  − E_refDMRG(a)`: how bad the reference is
* `ΔE_QC(g)    = E_QICAS-CASCI(g) − E_QICAS-CASCI(a)`: how much the answer moves
* the **suppression ratio** `ΔE_ref / |ΔE_QC|`

The yardsticks are the plain CASSCF (= 0) and the plain CASCI on HF orbitals.
`ΔE_QC` has to be small compared with the CASCI→CASSCF gap. Being small in
absolute terms is not enough.

## What the existing data already shows (no new runs)

O2, (12e,8o) target on the (12e,32o) reference, 30 geometries, compared with the
m = 32 / 1e-8 scan. These are medians over the scan; the 90th percentile of |ΔE_QC|
is in brackets.

| reference | ΔE_ref singlet | \|ΔE_QC\| singlet | ΔE_ref triplet | \|ΔE_QC\| triplet |
|---|---|---|---|---|
| m32, tol 1e-2 (~3 sweeps) | +0.27 eV | 0.009 (0.03) | +0.55 | 0.065 (0.27) |
| m16, 1e-8 | +1.78 | **0.009** (0.14) | +1.42 | 0.021 (0.08) |
| m8, 1e-8 | +3.11 | 0.060 (0.25) | +2.58 | 0.090 (1.29) |
| m8, 1e-4 | +3.13 | 0.109 (0.29) | +2.68 | 0.287 (1.35) |
| m4, 1e-8 | +4.08 | 0.337 (0.62) | +3.44 | 0.604 (1.79) |
| m4, 1e-4 | +4.23 | 0.432 (1.15) | +3.82 | 0.751 (2.07) |

The singlet at m16 suppresses the reference error by a factor of ~200. The
answer holds down to m8 and breaks at m4. Triplet tails come from a few fixed
points (1.0–1.25 Å and the 1.50/1.60 Å spike; `06_o2_runs.md` item 10).

Cu2O2:

* **(28e,36o) reference, (16e,14o) A target** (findings §30): the m8 reference
  is 1.5–1.9 eV above m64, yet the gap share moves by only 2–10 points.
* **(28e,56o) → (28e,32o)** (`02_copperox_runs.md`, 28e32o batch): m16 vs m64
  references differ by 1.5–1.8 eV, and the final m256 DMRG-CI differs by
  ≤ 0.07 eV at all six geometries.

**Gap in the evidence.** None of this varies the sweep count at fixed m in a
controlled way. `conv_thresh` is a poor proxy: at 1e-2 the reference stops
after 1–5 sweeps, unpredictably. The tol1e-1 scan differs from the others in
the reference space as well. The cleanest "poorly converged" knob is the
**sweep cap**.

## Design

### Knobs

| knob | values | why |
|---|---|---|
| m (reference) | 4, 8, 16, 32, 64 | spans "QICAS breaks" (m4) to "reference nearly converged" |
| `nsweeps` cap | 1, 2, 4, 8, 16, ∞ | ∞ = `conv_thresh 1e-8`, uncapped. Use `conv_thresh = 1e-12` for the capped runs so that only the cap stops them |
| anchor | m = 128, tol 1e-10, uncapped | defines ΔE_ref and ΔE_QC; one per geometry and spin |

Hold everything else fixed:

* the reference window;
* the target (an **exact CASCI**, so the target has no m of its own);
* the QICAS block (`HYBR`, 1000 iterations, the current thresholds);
* the SCF orbitals.

Log for every point: sweeps actually done (`props.h5 status/sweep`), QICAS steps
and whether QICAS hit its cap, and wall time per step.

### System 1: O2 (main panel; cheap, 30-geometry context already exists)

* (12e,8o) target on the (12e,32o) reference, `Inactive = 2`, the current
  templates.
* Geometries: **1.2075 Å** (equilibrium), **1.60 Å** (the known hard point and
  spike), **2.40 Å** (stretched, singlet and triplet near-degenerate).
  Singlet and triplet at each.
* Grid: 5 m × 6 caps × 3 r × 2 spins = **180 runs**, plus 6 anchors. Capped
  runs at m ≤ 16 take ~4 min, uncapped m64 ~20 min. That is roughly
  15–20 core-h in all, and a few hours of wall time as one array.
* Repeat at **two DMRG start guesses** for the 1- and 2-sweep columns. At 1–2
  sweeps the guess is most of the wave function, so this shows whether the
  robustness is just one lucky guess. This adds 60 runs. *Settled 2026-12-09:*
  every O2 run and every Cu2O2 36o run so far started from the HF determinant.
  The log line `Start guess in warm-up sweep: Single determinant` comes from
  `SOCC`. So the second arm is "omit `SOCC`", which the early Cu2O2 runs did
  (`Random numbers (default)`). No `init_type` is needed.

### System 2: Cu2O2 F00 and F100 (the "real" panel)

* **(28e,36o) in-plane reference** (`36o`, findings §30), with two exact-CASCI
  targets: (8e,8o) and (16e,14o) A. This is the best-characterised Cu2O2 window,
  every cut sits in a ≥ 8.5 eV gap, and the m-ladder at tol 1e-2 already exists.
* Grid: m ∈ {4, 8, 16, 32, 64} × cap ∈ {1, 2, 4, ∞} × {F00, F100} = **40 runs**,
  plus 2 anchors (m = 128 uncapped).
* **[cluster]** Cost: the 2-RDM needs ~173 GB at any m, so run on `httc_std`/`httc_mid`
  (240 GB), one job per node. Wall time is 20–60 min (it does not grow with m).
  About 40 node-h in all.
* **Why not the (28e,32o) target?** Its post-QICAS step is itself a DMRG that is
  not converged in m (m128 → m256 still moves it 0.6–1.0 eV), and m512 is broken
  (`02_copperox_runs.md`). That would mix two convergence problems. Keep it as a
  one-line addendum: "m16 vs m64 reference → ≤ 0.07 eV".
* **[cluster]** **Why not 56o/60o?** The 60o 2-RDM OOM-killed 20 of 24 jobs, and the 56o
  references at m16/m32 were ~15 eV out (§15, §23).

### Figures

1. **Categorical panel**, in the style of the existing figure. The x axis is
   grouped by sweep cap (1, 2, 4, 8, 16, ∞), with m increasing inside each
   group. Diamonds show the reference DMRG-CI, circles the QICAS CASCI and
   squares the QICAS CASSCF. Dashed lines mark the CASSCF (0) and the plain
   CASCI. Points where QICAS hit its cap are drawn hollow. Points where the CAS
   changed `NACTEL` get the existing ✕. One panel per (system, geometry, spin);
   the main text shows O2 triplet 1.2075 Å and Cu2O2 F00 (16e,14o).
2. **The money plot**: |ΔE_QC| against ΔE_ref, both on log axes, with all
   points of all systems. Colour encodes m and marker shape the sweep cap.
   Add the y = x line (error passed through unchanged), a band at 0.043 eV
   (1 kcal/mol), and a dotted line at 10 % of the CASCI→CASSCF gap. The claim
   holds if the cloud lies one to two decades under y = x and is flat in x
   until a knee. The knee (expected around m4 / 1 sweep) is where it breaks.
3. **Cost panel** (optional, supplementary): ΔE_QC against reference wall time.
   The point is that a 1–2-sweep m16 reference costs a few % of a converged
   one and gives the same answer.

### Expected outcome and what would falsify it

* Expected: flat |ΔE_QC| ≲ 0.05 eV for m ≥ 8 at any cap ≥ 2, while ΔE_ref spans
  0.1–4 eV. The breakdown would show at m4 and at cap 1 with a random guess.
* Report honestly: the triplet near equilibrium already shows fixed wrong
  solutions (+0.74/+1.15/+1.33 eV) and a 9–11 eV QICAS spike at 1.50/1.60 Å.
  If these persist in the grid, they belong in the figure as flagged points, not
  dropped. They are QICAS-minimiser failures, not reference failures, and the
  hollow markers separate the two.

## Practical notes

* **[cluster]** **Built 2026-12-09: [`robgrid_kit/`](robgrid_kit/README.md)**. It holds the
  input generator, the job-list array script and the log collector with the
  money plot. Not yet submitted. Its README has the sbatch lines and the open
  risks for the smoke test.
* **Naming and filing:** the grid runs in its own trees (`O2_robgrid/`,
  `CopperOx_robgrid/`), named `O2rg_<spin>_<r>_m<m>_nsw<n>[_rnd]`,
  `…_anchor` and `Cu2O2rg_<F>_36o_…`. The O2 sorter and `qicas_report` key on
  `conv_thresh`, which every capped run shares, so they would merge the caps.
  `robgrid_collect.py` reads the grid instead, and `o2_sort_runs.py` needs no
  change.
* **Inputs:** one per point, made by `make_robgrid_inputs.py` from the archived
  input echoes. They diff clean against them.
* **Baselines:** kept in every input (seconds for these targets), so every run
  is self-contained.
* **Order:** figure 2 from existing data is done (below). Next comes the O2
  smoke test, then the O2 families, then Cu2O2.

## The O2 9–11 eV spike is a lost active electron (2026-12-09)

Over all 720 archived O2 (12e,8o) runs, the CASCI on QICAS orbitals sits more
than 3 eV above the CASSCF in exactly 6 runs. Those are the triplet 1.50/1.60 Å
spikes (8.8–11.1 eV), and **in all 6, QICAS ends with `N_ActEl` ≈ 11.0**. The
CASCI then forces 12 electrons into that window. No other run passes 3 eV; the
next worst is 2.6 eV, with `N_ActEl` ≈ 11.99. `hybrid_reordering` is not the
cause: 4 of the 6 never reorder. So this is a QICAS-minimiser failure that one
number in the log detects. `robgrid_collect.py` marks it ✕ (`|N_ActEl − N| >
0.5`) and does not drop it, as "Expected outcome" asks. It is the same symptom
as Cu2O2 findings §1 (`N_ActEl` 9.96 for a (8e,8o) target).

## Example figures from existing data (2026-12-09)

Folder: `figures/robustness_examples/`. They are made by `robustness_plots.py`
in the same folder (`python robustness_plots.py <calc_result> <out>`), which
reads the 27Nov O2 scan CSVs and the 08Dec `28e32o_trajectory.csv`. No new runs.

* `fig1_o2_error_suppression.png`: the money plot (figure 2 of the design),
  built from the m × tol scans instead of the sweep-cap grid.
* `fig2_o2_along_bond.png`: reference error (top) and QICAS CASCI − CASSCF
  (bottom) along r, for m = 32/16/8/4.
* `fig3_cu2o2_28e32o_ref16_vs_ref64.png`: Cu2O2 m16 vs m64 reference, final
  answer vs reference error, with the HF-orbital gap for scale.
* `fig4_o2_iterscan.png`: CASCI − CASSCF against the number of QICAS iterations.
