# Known limitations

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](../README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

What the `&QICAS` module does not support, why, and what a user has to avoid.
Each item keeps the evidence and the planned fix, so nothing has to be
re-derived. Questions that are still open live in
[`To_check_on_the_code.md`](To_check_on_the_code.md).

## 1. Fiedler ordering of the DMRG reference is not supported

*Recorded 2026-11-02; established from the QCMaquis source, not yet by a test run.*

**Rule:** the reference `&DMRGSCF` must run with Fiedler ordering OFF, which is
the default. The DMRG log must show `Fiedler ordering OFF`, and
`parameters/orbital_order` in `results_state.0.h5` must be the identity
`1,2,…,L`.

**Nothing stops you.** `&QICAS` does not read `orbital_order`, so a Fiedler
reference runs to the end without an error, with wrong entropies and wrong
orbitals.

**Archive:** every reference ran with Fiedler OFF, so no result is affected.
All 5 `results_state.0.h5` files still in `Implementation_data/` carry the
identity order (checked 2026-11-02).

### Why

`&QICAS` side. `build_dmrg_mo_map` (`qicas_state_utils.F90`) maps DMRG site *k*
to the *k*-th RAS2 orbital of `FILE`, irrep block by irrep block. That holds
because `&RASSCF` hands QCMaquis its orbitals in that order. Only Fiedler
ordering changes it: `rasscf/cictl.F90:375` then sets QCMaquis's
`orbital_order`.

**[cluster]** QCMaquis side. The source checked is the one the build links,
`~/code/OpenMolcas-QICAS_dev/build/External/qcmaquis/src/qcmaquis/dmrg/framework/dmrg/`.
With a non-identity `orbital_order`, `results_state.0.h5` mixes two numberings:

* `OrbitalLattice.hpp` stores `order[site] = original orbital` (0-based;
  `LatticeHelperClass::getOrbitalOrder` subtracts 1). Its `label_int` and
  `label` properties go through `order`.
* **`twoptdm` (and `oneptdm`) are labelled by ORIGINAL orbital.**
  `models/measurements/tagged_nrankrdm_su2u1.h` (and `_2u1.h`) builds
  `labels_num` with `order_labels()` (`models/measurement.h:222`), which maps
  every site through `label_int`.
* **`dm_up`/`dm_down` are labelled by DMRG SITE.** They are
  `MEASURE_HALF_CORRELATIONS` (`models/chem/2u1/model.h:140`), written by
  `models/measurements/correlations.h`. Their `labels_num` are the raw lattice
  positions from `models/generate_mpo/corr_maker.hpp` (`label_.push_back(p0)`).
  Only the string `labels` are translated, and the `resort_labels` step permutes
  the operator positions, not the orbitals. The local measurements (`Nup`,
  `Ndown`; `local.h:90`) are labelled by site too.
* SU(2) references measure `dm_up`/`dm_down` through the SU2 → 2U1 transform
  (`models/chem/measure_transform.hpp`), which reuses the same lattice. The
  production runs therefore follow the same split.

`read_rdms` reads `labels_num` for both, so `build_exact_qicas_state` would
combine D in orbital order with γ↑/γ↓ in site order.
`verify_dmrg_mo_map_symmetry` checks only the γ pattern, so it may miss this
under a point group and cannot see it in C1.

### Fix (not implemented)

1. **Guard first.** In `read_rdms`, read `parameters/orbital_order` and stop with
   an error unless it is `1,2,…,L`.
2. **Support, if Fiedler references are ever wanted.** Map the `dm_up`/`dm_down`
   labels through `orbital_order` (site → orbital, subtract 1) before building
   the state. `build_dmrg_mo_map` then holds as written.
3. **Verify the fix by test.** Run a small C1 reference (e.g. O2 at equilibrium,
   m = 16) with Fiedler on. Check that `dm_up + dm_down` matches `oneptdm` (orbital
   order) only after the remapping, and that the QICAS CASCI energy agrees with
   the Fiedler-off run within DMRG noise.

**Paper:** the non-Fiedler remark was removed from Fig. 2 (2026-11-02). State
the restriction once in the text.
