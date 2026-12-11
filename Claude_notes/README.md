# QICAS project notes

Knowledge base for this project. Keep it current: when a run teaches something
that is not obvious from the input file, it belongs here.

| file | contents |
|---|---|
| [`01_workflow.md`](01_workflow.md) | what the QICAS workflow does, step by step, and what each output file means |
| [`02_copperox_runs.md`](02_copperox_runs.md) | inventory of the Cu2O2 runs with their settings and results |
| [`03_findings.md`](03_findings.md) | **what the last runs actually showed** — diagnoses, with evidence |
| [`04_strategy.md`](04_strategy.md) | what to run next and why |
| [`05_tooling.md`](05_tooling.md) | the scripts in `py4qiqas/` and how to use them |
| [`06_o2_runs.md`](06_o2_runs.md) | the O2 bond-stretch scans: inventory, the per-scan archive layout, inputs, what the scans show |
| [`12_cost_table.md`](12_cost_table.md) | wall times of DMRG-CI + QICAS + CASCI against plain CASSCF per reference space, m, tol and target, for every O2 and Cu2O2 run (from the logs); first step toward the paper's calibrated cost table |
| [`10_paper_methods_open_points.md`](10_paper_methods_open_points.md) | open points in the paper's methods sections (reordering, reference parameters, computational details): claims that rest on assumptions or thin evidence |
| [`11_other_correlation_methods.md`](11_other_correlation_methods.md) | discussion point: other correlated methods (perturbation theory as in Roemelt's ASS1ST / SCI-NEVPT2, p-DMRG, UNO/MP2 NOs, APC, pCCD/CC entropies) as QICAS reference; discussion of the Zotero `ActiveSpaceSelection` papers (UNO, FOD, ASS1ST, AVAS, ...); literature with DOIs and open questions |
| [`09_robustness_showcase_design.md`](09_robustness_showcase_design.md) | design of the m × sweep-cap grid (O2 + Cu2O2 36o) that shows the QICAS CASCI is insensitive to a poorly converged reference; the evidence already in hand |
| [`08_nicl2ph3_runs.md`](08_nicl2ph3_runs.md) | NiCl2(PH3)2 planar->tetrahedral scan: geometries, irrep order, the (16e,13o) baseline and why it is not HF-friendly |
| [`source_code/latest_change.md`](source_code/latest_change.md) | **the most recent edit to `src/qicas`**: what changed, why, effect on results, whether it is built/committed (2026-11-02: `COST` keyword alias, 1e-9 default comment, θ_max floor on every Newton denominator; ABEL/MSPR and AASS removed; not yet rebuilt or committed) |
| [`source_code/To_check_on_the_code.md`](source_code/To_check_on_the_code.md) | **open items only**: unanswered questions about what `src/qicas` assumes; settled items are deleted (restrictions move to `Known_limitations.md`) |
| [`source_code/Known_limitations.md`](source_code/Known_limitations.md) | what `&QICAS` does not support (e.g. Fiedler-ordered references) and how to stay clear of it |

2026-12-09 (later). **Robustness grid kit built** ([`robgrid_kit/`](robgrid_kit/README.md),
not submitted): 246 O2 inputs + 42 Cu2O2 36o inputs, an array script, and a
collector that writes `robgrid.csv` and the money plot. **The O2 9–11 eV triplet
spike is a lost active electron.** All 6 runs above 3 eV, out of 720, end QICAS
with `N_ActEl` ≈ 11 in a 12-electron target (`09_…design.md`). The DMRG start
guess has been the HF determinant (`SOCC`) in every O2 run, not random as
`01_workflow.md` said. `scan_logs.py` counted QICAS steps wrongly; that is fixed.

2026-12-09. **Run inventory brought up to the `Implementation_data_27Nov2026` and
`_08Dec2026` snapshots.** Cu2O2: the (28e,32o)-on-(28e,56o) batch
(`02_copperox_runs.md`). The final DMRG-CI moves ≤ 0.07 eV between an m16 and an
m64 reference, and every m512 number is broken. O2: eight new scans (item 10),
the iterscans and the `qicasorb_dmrgCI` runs (`06_o2_runs.md`). Robustness
showcase design: `09_robustness_showcase_design.md`.

2026-11-24 (later). **O2 scan folders now name the DMRG reference space**:
`scan_<target>_ref<ne>e<no>o_m<m>[_tol<t>]`, all five renamed (`06_o2_runs.md`, Layout). The
analysis output is unchanged by the rename. New arrays `241862`/`241863` (singlet/triplet):
(12e,26o) reference, m = 8, `conv_thresh = 1e-4`, `nsweeps = 5`.

2026-11-24. **O2: fifth scan sorted and analysed, `scan_12e8o_ref16e32o_m8_tol1e-1`** (m = 8,
DMRG `conv_thresh = 1e-1`, **and an all-electron (16e,32o) reference instead of (12e,32o)**, so it is not a clean threshold test; jobs 241744–241813; `06_o2_runs.md` item 9). One sweep per reference,
no cheaper than m = 8 at 1e-8, and worse: the triplet CASSCF on QICAS orbitals loses the well at
1.00–1.21 Å (+0.7 to +1.3 eV), the CASCI on QICAS orbitals is 0.5–0.7 eV (median) above the
CASSCF with an 11 eV spike at triplet 1.50 Å. Their scratch (7.1 GB) is deleted, along with the
scratch of the abandoned first try 241718, after the logs and QCMaquis logs were byte-checked
against the archive. The 120 `O2_geom_qicas_24174{4,5}_*.slurm{out,err}` files were deleted too (stderr only module and plotting warnings). Tooling: the sorter
knows the new `*_MO_diagram.png`; `o2_cas_spaces.py` has 8 colours with the old scans pinned;
the CASCI − CASSCF panel is capped at 3 eV ([`05_tooling.md`](05_tooling.md)).

2026-11-17. **NiCl2(PH3)2 new data sorted** (`08_nicl2ph3_runs.md`). The two finished (24e,18o) C1
singlets (140°, 108°) are archived and analysed: **both are wrong solutions with no Ni in the active
space** (Ni d 0.13-0.14; P-H bonds, P 2p core and P-H σ* instead), 2.9-3.2 eV above the (16e,13o) C1
chain at the same angle. The 4-day CASSCFs bought nothing. **The TB1 gap fills `234771`/`234772`
failed on a full home quota** (0-byte outputs, no scratch), so 16e15oTB1F is still 8/10.
`nicl2_baseline_scan.py` now reads wrapped occupation rows (C1 > 10 orbitals were cut at 10).

2026-11-16. **NiCl2(PH3)2 (24e,18o) C1 baselines abandoned as too costly** (`08_nicl2ph3_runs.md`,
"Outcome"). Each CASSCF took 3.5-4.2 days (41-51 iterations at 1.3-2.7 h each), not the estimated
1 day. Only the 140° and 108° singlets finished and converged. The other 18 tasks of `234732`/`234733`
were cancelled before their wall time, and their scratch (~406 GB) was deleted. Scratch also cleared of
the finished NiCl2PH3 runs (06/10 base, TB1 fills, empty TB1_fwd dirs). The NiC10H10 scratch was not touched.

2026-11-10 (later). TB1 172°/156° gap fills submitted (`234771`/`234772`, 172° with LEVShft 1.0; **both failed on disk quota, see 2026-11-17**). **NiCl2(PH3)2 (16e,15o) TB1 chain done** (`08_nicl2ph3_runs.md`). It gives a
good 3B1 = (xz)¹(x2-y2)¹ at 8/10 points. The singlet and triplet cross at **~143.5°** (C1 16e13o:
~135°), and the triplet is 1.15 eV below at 108°. The 156° point was lost because the earlier
archive pass deleted the scratch of a running job. Scan plot `nicl2_series_comparison.png` now
has a (16e,15o) panel.

2026-11-10. **NiCl2(PH3)2 (16e,15o) C2v chains** (`08_nicl2ph3_runs.md`): the singlet keeps
the Ni 3d at all 10 points and lies 1.25 eV below 16e13o. The extra orbitals are Ni 3p/4p, which
are inert. The TA1/TA2/TB2 triplets lost the doubly occupied 3d (Ni d 2-3, Cl lone pairs active),
so they are wrong. TB1 is good at 180° and 164° (S-T 1.07 / 0.65 eV); its chain failed to converge at 172° and was killed at 156°. All loose runs are archived (2026-11-10).

2026-11-09. **Our results against the literature** (findings §32). Our (16e,14o) is the
literature CAS(16,14), with the same irrep split and the same curve, +8 kcal mol⁻¹ at F00
(probably basis). Like the literature CASSCF, it is ~19 kcal mol⁻¹ too low at F00 against
fp-AFQMC and has a spurious F80 well. So the plain CASSCF is QICAS's yardstick, not a
benchmark. The QICAS CASCI sits a further 14 kcal mol⁻¹ below it at F00.

2026-11-09. **The (40e,60o) batch: 4 of 24 finished; 20 were killed and none rerun**
([`02_copperox_runs.md`](02_copperox_runs.md)). The 20 were OOM-killed while measuring
the 60-orbital 2-RDM, two jobs to a 2 TB node, even though Slurm reports
`COMPLETED 0:0`. The `--exclusive` rerun `232421` stayed pending on
`QOSMaxCpuPerJobLimit` and was cancelled.

2026-11-09. **NiCl2(PH3)2 C2v window is `Ras2 5 3 2 3`** (`08_nicl2ph3_runs.md`):
it beats the old 6 3 1 3 singlet at every point; the 6 3 1 3 singlet baselines are
deleted and the 5 3 2 3 series is now the C2v `16e13o` (tag `16e13oW` retired).
Follow chains `16e13oF`/`16e13oTF` sorted and analysed.

2026-11-09. **The CopperOx archive is slimmed from 19 GB to 1.5 GB, O2 from 3.4 to 2.0 GB**: the CI vectors and
the QCMaquis integrals that no script reads are stripped from every `.h5`, and the
copies across the three trees are hard links. `sort_results.sh` now does both
when it files a run. The analysis output is byte-identical before and after
(`05_tooling.md`, "A slim archive").

2026-11-06. **NiCl2(PH3)2 (16e,13o) baselines sorted and analysed**
(`08_nicl2ph3_runs.md`): smooth 180°–132°; the SCF switches occupation at 124°
and the CASSCF at 124°/108° lands in a solution without the Ni 3d -- those
baselines are unusable until re-run from 132° orbitals.

2026-11-04. **A (40e,60o) reference batch is submitted** (array
`232307` = jobs `232308`–`232331`, 24 jobs, no results yet;
[`02_copperox_runs.md`](02_copperox_runs.md)). It is the 42o window plus the
out-of-plane `b2g`/`au` and more virtual orbitals, every cut ≥ 10 eV at all
six geometries. m = 8/16/32/64 at tol 1e-2, with QICAS to (16e,14o) A and to
(20e,18o), each followed by the **CASCI on QICAS orbitals only**.

The **(36e,42o) batch** that preceded it is now written up (findings §31). It
is 36o plus the out-of-plane `b3u`/`b1g`, 24 runs, with targets A and
(20e,18o) = A ∪ B2.
- Those orbitals in the reference leave A within 1.6 points of 36o.
- The plain (20e,18o) CASSCF lies 2.2 eV below A's, but QICAS CASCI recovers
  only 0.6 eV of that: 41–48 % of its gap.
- Both targets' QICAS CASCI have the same profile shape error (~0.5 eV,
  F00→F80).
- The first nested-bound violation (42o above 36o by 35 meV at m = 8, F20).
- The three late (20e,18o) CASSCF baselines (F20, F60, F100) are now complete and archived (2026-11-09).

2026-11-03. **The (28e,36o) in-plane reference is in** (`231059`–`231075`,
`231173`–`231360`, 24 runs at m = 8/16/32/64, findings §30). Target A closes
**59–63 %** of its gap, up from 41 % on 29o, and (8e,8o) closes 68–72 %. The answer
settles by m = 32 (m = 32 vs 64: ≤ 0.3 points), while the reference is still
0.3 eV short. The share of the gap is flat along the path, but the F00→F80 profile is still off by
0.55 eV (0.89 eV on 29o). **144 runs / 189 calculations** in the archive
(128 / 159 VTZP D2h).

2026-11-02. **The (16e,14o) window batch is in** (`230043`–`230091`,
48 runs, findings §29). The out-of-plane reference `29oop` is *worse* than the
in-plane `29o` for the in-plane target, by 2–7 points of gap closed. The
out-of-plane targets `16e14oB1`/`16e14oB2` have plain CASSCFs **0.5–1.45 eV
below** it at every geometry. `conv_thresh` 1e-2 vs 1e-8 changes nothing (≤ 0.2
points). Trust is now decided by the two final energies alone, never by sweep
count.

2026-09-29: **O2 bond stretch: four scans are in**, 30
geometries × 2 spins each, all on a (12e,32o) reference: target (8e,6o) at
m = 16, and (12e,8o) at m = 32, at m = 8, and at m = 32 with DMRG
`conv_thresh = 1e-2` ([`06_o2_runs.md`](06_o2_runs.md)). **The O2
archive is one folder per scan, each run split into `qicas/`, `dmrg/` and
`casscf_casci/`**, with one baseline per target space; new runs are filed by
`o2_sort_runs.py` and read through `o2_layout.py`
([`05_tooling.md`](05_tooling.md#o2-scripts-o2_py)). Headline: with m ≥ 16 the
CASSCF on QICAS orbitals is the CASSCF; the CASCI on QICAS orbitals is what
tracks the reference quality — smooth at m = 32, noisy at (8e,6o) m = 16, and at
m = 8 the triplet orbital optimisation lands 1.1–1.3 eV too high near
equilibrium. **The 1e-2 threshold** (3 sweeps, ~4× cheaper) still gives the
CASSCF, but its triplet CASCI on QICAS orbitals is 0.1–0.3 eV worse than at
1e-8 in places — between m = 32 and m = 8 in quality (`06_o2_runs.md` item 8).

2026-09-16: O2 started; the first arrays (`221688`, `221690`) had wrong electron
counts and overwritten baselines, fixed before any scan in the archive.

2026-09-15: The archive gained **two levels, basis set and
symmetry** — `<tree>/<basis>/<space>/<symmetry>/…` — and the analysis now writes
to `analysis/<basis>/<symmetry>/` ([`05_tooling.md`](05_tooling.md)). The first
**VQZP** runs are in (`221364`, `221365`, `221402`), and a **nosym (C1)** geometry
scan is prepared in `prep_dir/`, built to need no `Alter` (findings §25,
[`02_copperox_runs.md`](02_copperox_runs.md)). Then `221401` landed, in the large
contraction, so the same (30e,56o) m = 16 calculation now exists in three basis
sets. **QICAS gets worse as the basis grows**: 84 → 76 → 58 % of the (8e,8o) gap
closed. It is the reference that degrades, not the problem, and the cause (the
copied window, or m) is untested (§26, `analysis/basis_set_comparison_D2h_F00.png`).

**The nosym reference window is now chosen by one criterion only: every cut must
sit in a large SCF MO-energy gap at every geometry**, judged by the smallest gap
over F00…F100 (§27). That gives **(28e,62o)**, `Inactive = 22`, `Ras2 = 62`, with
smallest gaps of 10.8 eV at the bottom and 3.8 eV at the top. Every earlier nosym
window failed it somewhere, at 0.04–0.54 eV. Its six inputs are in `prep_dir/`.
The first nosym point is in (`221411`, F00, on the older (32e,48o) window): its
(8e,8o) CASSCF is the D2h solution, its (16e,14o) CASSCF a different one 1.22 eV
lower (§28).

Before that, 2026-09-11: the first run with two target spaces (`221036`, §24);
2026-09-10: the nested-space check tightened to matched bond dimension (§23).

**120 runs in the archive** (2026-11-02), 141 calculations (a two-target run counts once per
target): 104 runs / 111 calculations in `ANO-RCC-VTZP` D2h, 12 / 24 in `ANO-RCC-VTZP`
C1, 3 / 4 in `ANO-RCC-VQZP` D2h, and 1 / 2 in the large
`ANO-RCC_Cu-10s9p8d5f4g_O-8s7p4d3f` D2h. `run_analysis.sh` reads the archive and nothing else, so an unsorted run
is listed and skipped rather than plotted. Both VTZP geometry scans, 23- and
29-orbital, are complete.

**Numbers are not kept in these notes.** They change with every batch and live in
`Implementation_data/CopperOx/analysis/qicas_report.csv` (every flavour, told
apart by its `basis` and `symmetry` columns), regenerated by
`./py4qiqas/run_analysis.sh` along with the plots in
`analysis/<basis>/<symmetry>/`. What is written down here is what the numbers
*mean*: the workflow, the patterns that hold, and the ways runs break.

**Current headline:** the **reference space is the only knob that moves the
answer**, and bigger keeps winning, now over five spaces — 23o → 29o → 40o →
56o → 80o closes 37 % → 56 % → 71 % → 85 % → **91 %** of the CASCI→CASSCF gap at
`F00`. Findings §22.

The geometry scan says the same thing along a second axis: with the 23-orbital
reference the gain **decays** across the coordinate (40 % at `F40` → 31 % at
`F80`), while with the 29-orbital one it is **flat at 54-56 %** at every usable
point. A reference that is merely adequate at `F00` is not adequate at `F80`,
which is the property that matters before anyone computes a reaction profile.
Findings §19.

The 80-orbital
reference (`_80orbs`, `220679`) sits 4.56 eV *below* the (8e,8o) CASSCF, and the
active space it picks is **95 %** the CASSCF one (|det S| 0.32 → 0.33 → 0.60 →
0.90 → **0.95** across the five spaces). It costs 5 h 57 m.
Findings §11, §14, §22.

**But the 80-orbital reference is not converged in m** — it is still falling
2.1 eV per doubling of m and its best point swept only 14 times, so **+0.240 eV
is an upper bound, not the answer**. An m = 128 run is the top of the strategy
list (item 0a). Its m = 16 and m = 32 points used to be plotted hollow; with the
nested-space check taken at matched m they pass and are solid (§23).

Eleven things to know before using this:

* **Without symmetry, the reference window has one selection criterion: cut only
  where the SCF MO-energy gap is large at every geometry.** In C1,
  `Inactive`/`Ras2` slice the energy-ordered orbitals, and `Alter` is ruled out to
  keep the workflow black box. A cut through close orbitals flips with SCF noise
  and along the scan, so the reference stops being one space. Take the smallest gap
  over all geometries: (28e,62o) holds 10.8 eV at the bottom and 3.8 eV at the top,
  while the windows before it fell to 0.04–0.54 eV. Findings §27.

* **Basis set and symmetry are flavours, and flavours never mix.** VTZP and VQZP
  are two Hamiltonians. D2h and C1 share one but not the orbital windows: a C1
  `Inactive`/`Ras2` slices the energy-ordered orbitals, and the C1 (8e,8o) window
  shares only 7 of its 8 orbitals with the D2h one. Every (basis, symmetry) pair
  has its own baselines, zeros, variational checks and figures, and the archive
  files a run by the basis and point group its log reports, not its input. A
  per-irrep window copied into a bigger basis is not safely the same space either:
  the identical (30e,56o) m = 16 input closes 58 % of the (8e,8o) gap in the large
  contraction against 84 % in VTZP. The one figure that compares basis sets on
  purpose is `plot_basis_sets.py`. Findings §25, §26,
  [`05_tooling.md`](05_tooling.md).

* **A run can carry several target spaces, and then it is several
  calculations.** Since `221036` the target is in the *file* names
  (`.8e8o_qicas*`, `.16e14o_qicas*`), not the run name. Each target is filed,
  analysed and listed (`target_cas` in the CSV) on its own. On one 29-orbital
  m = 16 reference, (8e,8o) closes 56 % of its gap, the same as m = 128, and
  (16e,14o) closes 41 %. The (16e,14o) CASSCF, not the DMRG, is now the costliest
  step. Findings §24.
* **A converged CASSCF can be the wrong wave function.** At `F100` the plain
  baseline CASSCF collapsed into a mostly inert active space — 6 of its 8 active
  orbitals pinned at 0 or 2 — and sits **0.93 eV above** the CASSCF built on
  QICAS orbitals, whose active space it has **zero overlap** with. It converged
  cleanly; nothing upstream rejected it. `qicas_report.py` now checks for this and
  the scan plots shade that column, because it is the *zero* every other energy
  there is measured against. **The whole `F100` column is unusable until its
  CASSCF is re-run from better orbitals.** Findings §20.
* **The geometry is not validated anywhere.** `F60` failed twice on a typo — one
  oxygen *z* coordinate 0.20 Å off the Cu–Cu midpoint, which drops D2h to C2v, and
  with `group = full` OpenMolcas silently built 4 irreps instead of 8. Every point
  of this coordinate is D2h; all six files are now correct and in sync between
  `prep_dir/` and `template_files/geoms/`. Findings §21.
* **Run names are not evidence.** `_LAS` has meant two different reference
  spaces, one run named `m512` ran m = 50, one named `m256` ran m = 512, one
  named `_XXLAS` ran the 40-orbital `_XLAS` space, and another `_XXLAS` ran a
  56-orbital space with the wrong electron count. Read `Inactive`/`Ras2` and
  `max_bond_dimension` from the log, and the sweep count from
  `*.chkpfiles/*/props.h5` — `qicas_report.py` and every plot already do.
  The 2026-09-07 scan batch carries **no tag at all**: `220588`/`220589`/`220592`/
  `220594` ran the 29-orbital space while the same-looking `220562`/`220563`/
  `220566`/`220595` ran the 23-orbital one.
  The tag→space mapping is in [`02_copperox_runs.md`](02_copperox_runs.md).
* **Short of m convergence is not broken; stuck is.** In the 80-orbital space the
  QICAS answer varies by only 0.13 eV across m = 16…64 while the reference falls
  4 eV. §22 read that as broken references hiding behind good answers, because it
  measured them against the 56-orbital reference at m = 256. At matched m they
  pass: they are simply below m convergence, and the stable answer is §12's
  decoupling. What does wreck the answer is a reference **stuck** above what a
  contained space reaches at the *same* m (`220026`, `220025`, `220393`). The
  **nested-space check at matched m** is the guard for that — never accept a
  number because it looks plausible next to its neighbours. Findings §22, §23.
* **Trust is decided by energies, never by sweep count** (2026-11-02). The
  references are meant to be unconverged. The 56-orbital m = 16 reference
  `220026` swept 63 times and still landed **14.6 eV above** the 40-orbital
  reference at the same m. Two tests are used. First, the reference must not sit
  above one taken in a space it contains **at the same or a smaller m**, nor above
  the same window at a smaller m. Second, the QICAS CASCI must lie below the
  CASCI on SCF orbitals. Above a contained space at a *larger* m says only that
  the run is short of m convergence, which is not a defect. `qicas_report.py`
  runs both and the plots draw a point hollow when either fails. Findings §16,
  §23; [`05_tooling.md`](05_tooling.md#trust-is-decided-by-energies-only-2026-11-02).
* **A size does not name a window.** Two (28e,29o) references (`29o`, `29oop`)
  and three (16e,14o) targets (`16e14o`, `16e14oB1`, `16e14oB2`) are in the
  archive. Targets carry a variant in their tag and folder. References are told
  apart by `qicas_report.REFERENCE_NAMES`, and a new window of an existing size
  must be added there ([`05_tooling.md`](05_tooling.md)).
* **The m floor does not visibly grow with the reference after all.** §15 read
  the 56-orbital m = 16/32 failures as a floor. They are stuck runs: a second
  m = 16 run (`220912`) lands 15 eV lower, passes the matched-m bound, and gives
  an answer within 0.1 eV of m = 50…256. m = 8 works in 40 orbitals, m = 16 in 56
  and 80. What survives of §15 is the warning that a single low-m run *can* get
  stuck and look like a floor — check it against the contained space at the same
  m before believing it. Findings §15, §22, §23.
* **Do not rank runs by final FQI or captured entropy** — not across reference
  spaces and not across bond dimensions. Both sum entanglement over the orbitals
  outside the CAS, and a coarser or larger reference has a different amount to
  leave out, so both move *opposite* to quality. The best FQI in the whole set
  (0.073) belongs to a run whose answer is 0.4 eV worse than the best. FQI only
  compares runs that share a reference space **and** a bond dimension. §11, §16.
* **m = 512 is broken, not merely missing** (findings §9, §10). It stops after
  1–2 sweeps in every reference space tried — 23o, 29o and 40o — and lands
  6–13 eV above the same space at smaller m. The cause is known and the fix
  (`sweep_bond_dimensions`, `alpha_initial`) is still unapplied.
* **A QICAS run costs 18–7957× the CASSCF it replaces.** The reference DMRG-CI is
  still 80–99.9 % of it, but the QICAS minimiser is no longer free in the large
  spaces: up to 1000 iterations and 12 minutes in the 56-orbital reference.
  Wall times are not comparable across batches — the baseline CASSCF, identical
  physics every time, varies 6–19 s with the node. Findings §13, §18.

**Runs deleted 2026-09-07:** `219768` and `219769`, the older half of the two
duplicate 40-orbital pairs, and the incomplete `220593`. The surviving `220390`
and `220391` are identical to ~1e-11 eV and carry the `QCMaquis.log` the older
pair lacked — but the §17 correction they established (run-to-run noise is
round-off when the sweep count matches) can no longer be regenerated from disk.

**Runs deleted 2026-09-02:** the two 63-orbital `_LAS` runs (`219448`, `219449`)
and the mislabelled `219597`. Findings §1, §2, §6 and §7 rest on them and can no
longer be regenerated from disk — `02_copperox_runs.md` is the only record now.

The 63-orbital reference is still ≥ 8.14 eV unconverged (findings §7, §8) and
nothing derived from it should be acted on — but it no longer blocks the project.
