# Latest change to the QICAS source

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](../README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

**[cluster]** *2026-11-02. Working tree of `~/code/OpenMolcas-QICAS_dev`, on top of commit
`71d98c925c` ("Point group symmetry implemented…"). **Not committed and not
rebuilt yet.** The two deletions (§4) are staged with `git rm`; everything else
is unstaged. All 25 Fortran files of `src/qicas` compile to object files with
the build's own flags (`-Wunused-variable` clean), with modules written to a
scratch directory. The installed binary is still the old code until `make` is
run in `build/`.*

Two batches, same day:

* §1–3 (fixes): `rdinp_qicas.F90`, `init_qicas.F90`, `qicas.F90`,
  `minimizer.F90`.
* §4–5 (cleanup, ABEL and AASS removed): `CMakeLists.txt`, `init_qicas.F90`,
  `minimizer.F90`, `orbital_ordering.F90`, `qicas.F90`, `qicas_data.F90`,
  `rdinp_qicas.F90`, `read_rdms.F90`. Deleted: `qicas_make_sr_blocks.F90`,
  `qicas_ms_transform.cpp`.

`git diff --stat HEAD -- src/qicas` over both batches: 10 files, +25/−480.

## 1. Cost-threshold keyword: `COST` now accepted next to `COTH`

**Before.** The parser keeps the first four letters (`rdinp_qicas.F90:64-66`)
and matched only `case ('COTH')`. The log label (`qicas.F90:121`), the parser's
error message and the comments all spelled the keyword "COstTHre". A user who
copied the name from the log wrote `COSTthre`, which hit `case default`
("Unknown keyword in input") and stopped the run. It never failed silently.

**Now.**
* The parser has `case ('COTH','COST')`.
* The canonical name is **COTHre** everywhere: the log label
  `Cost threshold (COTHre)`, the error message, and the comments in
  `init_qicas.F90` and `minimizer.F90`.

**Effect on results:** none. Every input that ran before still runs the same.

## 2. Cost-threshold default: the comment now says 1e-9

**Before.** The comment at `rdinp_qicas.F90:139` said the default is
`1.0e-7`. The code sets `COSTTHRE = 1.0e-9_wp` (`init_qicas.F90:59`).

**Now.** The comment says `1.0e-9`.

**Effect on results:** none. All 1363 "Cost threshold" lines in the logs under
`Implementation_data/` show `1.0000E-09`.

## 3. θ_max bound now covers near-zero Hessian pairs

**Before** (`minimizer.F90`, step loop):

    denom_min       = s·max|g| / θ_max
    level_shift_eff = max(0, max(denom_min, LEVE) − h_min)
    denom_pq        = h_pq + level_shift_eff        (X_pq = 0 if |denom| ≤ 1e-12)

`h_min` is taken only over the allowed pairs with |h_pq| > `HESS_ZERO` = 1e-12.
Those pairs get denom_pq ≥ max(denom_min, LEVE), so |X_pq| ≤ θ_max. A pair with
|h_pq| ≤ 1e-12 gets denom_pq ≈ level_shift_eff instead, which gives two cases:

* level_shift_eff = 0 (well-conditioned Hessian): denom ≈ 0, so the pair is
  **skipped**, even when its gradient is nonzero.
* 0 < h_min < max(denom_min, LEVE): level_shift_eff < denom_min, so the pair's
  |X_pq| can **exceed θ_max**. For example, h_min = denom_min/2 allows up to
  2θ_max.

The header comment also claimed these pairs were excluded ("restricted to
|h_pq| > HESS_ZERO"), which the code did not do.

**Now:**

    denom_floor     = max(denom_min, LEVE)
    level_shift_eff = max(0, denom_floor − h_min)          (same value as before)
    denom_pq        = max(h_pq + level_shift_eff, denom_floor)

* **Every allowed pair gets |X_pq| ≤ θ_max, with no exception.** The main-text
  sentence "a bound built into the denominator, not a clip" is now exactly true.
* **The pairs that set h_min take the same step as before.** For them,
  h_pq + level_shift_eff ≥ denom_floor already holds, so the `max` changes
  nothing.
* **Behaviour change for near-zero pairs.** A pair with |h_pq| ≤ 1e-12 and a
  nonzero gradient now always takes a damped step,
  X_pq = −s·g_pq/denom_floor, bounded by θ_max. Before, it was either skipped
  (shift 0) or unbounded (small positive shift).
* The `|denom| > HESS_ZERO` guard stays. Now it can only fire if denom_floor
  itself is below 1e-12 (e.g. LEVE = 0 and a vanishing gradient).
* The "No admissible orbital-rotation directions" exit is unchanged: it still
  counts only pairs with |h_pq| > 1e-12.

**Effect on results:** none where no allowed pair has |h_pq| ≤ 1e-12 while its
gradient is nonzero, which is the usual case. Where such pairs exist, the
trajectory can change. To find out whether a run was affected, rerun it with
the new build and compare the final F_QI and the CASCI energy.

## 4. ABEL (SU2 → 2U1 projection inside QICAS) removed

**What it was.** With `ABEL`, `qicas_make_sr_blocks` transformed the SU2
checkpoint into a 2U1 checkpoint at 2Ms = `MSPRoj` (default 2S), through the C
wrapper `qicas_ms_transform.cpp` around `maquis::transform`. It measured
`twoptdm`, `dm_up`/`dm_down` and the four `transition_twoptdm_*` blocks there,
and redirected `RDMS` to the new results file.

**Removed:**
* both source files, and their entries in `CMakeLists.txt` (the `.cpp` was
  added only `if (DMRG)`);
* the keywords `ABEL` and `MSPRoj`. `MSPR` only set the target of that
  projection;
* `PROJ_ON_2U1`, `MS_PROJ` and `MS_PROJ_UNSET` in `qicas_data`, `init_qicas`,
  `rdinp_qicas` and `qicas`;
* the driver's call and its two log lines ("Required 2U1 projection (ABEL)",
  "Ms projection 2Ms (MSPRoj)").

**Kept:** `SPIN` (`parameters/spin` = 2S, read by `read_rdms` and used
elsewhere), and its comment in `qicas_data`.

**Now.** `RDMS` is always consumed as given. It must already contain `twoptdm`
and `dm_up`/`dm_down`, which is what `MEASURE[2rdm]` in the `&DMRGSCF` step
produces. Every production run already worked this way.

**Effect:** none on production results. An input with `ABEL` or `MSPR` now
stops at input with "Unknown keyword". No input under `Implementation_data/`
uses either.

## 5. AASS (adaptive active-space size) removed

**What it was.** `extend_active_space` (`orbital_ordering.F90`) promoted the
single most entropic non-active orbital into the active space when it beat the
weakest active orbital, changing `NACTOR` and the per-irrep quota. It ran as the
`INITord`/`ITMOde` mode `AASS`, or through the shortcut keyword `AASS`, which
set both.

**Removed:**
* `extend_active_space` and its `public` line;
* the `AASS` cases in the dispatchers of `qicas.F90` and `minimizer.F90`;
* the `AASS` shortcut keyword, and `AASS` as an accepted mode value.
  `check_ord_mode` now accepts only `NONE`, `ENTROPY` and `HYBR`;
* code that only `extend_active_space` used: the `'inactive'` and `'virtual'`
  ranges of `order_orbitals_by_entropy`, and `sort_ascending`.
  `order_orbitals_by_entropy` keeps `'active'` (used by `hybrid_reordering`)
  and `'all'`. Its error message now lists `active, all`;
* comments and module headers updated to match.

**Effect:** none on production results. All 1361 QICAS logs under
`Implementation_data/` show `INITord` = `ITMOde` = `HYBR`.

**[cluster]** **Breaks one template.** `Implementation_data/{O2,CopperOx}/prep_dir/test.inp`
still sets `ITMO` to `AASS` (line 64). With the new build a run from either
template stops with "Unknown ordering mode". Change it to `HYBR` (what
production used) or `NONE`. Not edited here, because `Implementation_data/` is
read-only.

## Follow-ups (not done)

* Rebuild (`make` in `build/`) when no production job is using the binary,
  then commit. The rebuild also drops `qicas_ms_transform.cpp` from the link.
* **[cluster]** Fix the `ITMO AASS` line in the two `prep_dir/test.inp` templates (§5).
* ~~Paper, Figs. 2–3: AASS~~ **done 2026-11-02.** Fig. 2: `extend_active_space`
  is gone from the initial-reordering box; the `INITord` key lists
  NONE/ENTROPY/HYBR, without the AASS line; the shortcuts are `EREO`, `HYBR`.
  Fig. 3: the reorder box reads "ENTROPY / HYBR".
* ~~Paper, Fig. 3~~ **done 2026-11-02.** The level-shift box defines the floor
  η = max(s·max|g|/θ_max, LEVE) and μ = max(0, η − h_min), and says every
  denominator is ≥ η, so |X_pq| ≤ θ_max for all pairs. The Newton-step box
  reads X_pq = −X_qp = −s·g_pq/max(h_pq+μ, η). The admissible-pairs box notes
  that pairs below 1e-12 still take a step. The caption names η. (The symbol is
  η, because d is already γ↑+γ↓ in the rotation box.) The main-text sentence
  "a bound built into the denominator, not a clip" needed no change.
* A test is still missing: a case with a near-zero Hessian pair to check that
  max|X| ≤ θ_max. The logged MaxTheta is an eigenvalue angle from `Exp_eig`,
  not max|X|.
