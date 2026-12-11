# Cu₂O₂²⁺: gaps in the Zotero folder (2026-12-08)

> **Status 2026-12-08, later the same day.** Stein 2016, Barcza 2011, Blunt 2020, Lei 2025, Malone 2022 and arXiv:2605.11257 are now in the folder and covered in [`07_CopperOx_literature_review.md`](07_CopperOx_literature_review.md) (summary table and §4.7), which replaces the curves below. The other papers listed here are still missing from Zotero.

Compared: Zotero group library *Core-excited MCSCF* → QICAS → Systems → Cu2O2 (10 entries, 8 distinct papers), and [`07_CopperOx_literature_review.md`](07_CopperOx_literature_review.md). ΔE = E(bis) − E(peroxo), kcal mol⁻¹. "(not read in full)" marks papers known only from an abstract or from other papers.

## Orbital-entropy work on this molecule

The closest precedents for QICAS on Cu₂O₂²⁺ are missing from the folder, although both are elsewhere in Zotero.

- [Stein 2016](https://doi.org/10.1021/acs.jctc.6b00156): entropy-based selection along the same six-point path. Starts from DMRG(48,36)[500]-SCF, drops orbitals below 1 % of the largest single-orbital entropy, keeps (32,28). Extrapolated ΔE(F = 0) = 21.8. In My Library only, as the arXiv preprint.
- [Barcza 2011](https://doi.org/10.1103/PhysRevA.83.012508): single-orbital entropies and mutual information for both isomers in D2h, (26,44), Hartree–Fock orbitals, all eight irreps. Total correlation 3.49 (peroxo) and 5.39 (bis). ΔE = 112 kJ/mol = 26.7. In the group library under QIT. Useful for the open b3u/b1g/b2g/au question (04_strategy, item 1).
- [Bensberg 2023](https://doi.org/10.1021/acs.jpclett.2c03905) (not read in full): corresponding active spaces along reaction paths. Method paper; whether it treats Cu₂O₂ was not checked.

## Full isomerization curves

| Method, (28,32) space | 0 | 0.2 | 0.4 | 0.6 | 0.8 | 1 | Source |
|---|---|---|---|---|---|---|---|
| DMRG-CI, unoptimised orbitals | −12.8 | −20.9 | −21.5 | −16.7 | −10.0 | 0 | [Yanai 2010](https://doi.org/10.1063/1.3275806), large basis |
| DMRG-SCF | 26.4 | 17.9 | 11.0 | 5.1 | 1.1 | 0 | same |
| DMRG-SC-CTSD | 37.4 | 29.0 | 22.0 | 14.4 | 6.1 | 0 | same |
| HCI-SCF | 22.4 | 14.3 | 8.2 | 3.7 | 1.0 | 0 | [Blunt 2020](https://doi.org/10.1063/5.0023353) |
| SC-NEVPT2(s) | 41.3(8) | 33.5(9) | 26.3(9) | 19.9(8) | 9.3(9) | 0 | same |
| iCISCF | 18.5 | 11.1 | 5.6 | 1.1 | −1.3 | 0 | [Lei 2025](https://doi.org/10.1021/acs.jctc.4c01596), arXiv version |
| NEVPT2s | 40.9 | 35.4 | 30.5 | 23.9 | 13.1 | 0 | same |
| SDSPT2s | 40.6 | 35.1 | 30.2 | 23.6 | 12.7 | 0 | same |

- **Yanai 2010 bears on finding §32.** The (36e,42o) reference DMRG-CI there has the same spurious well as Yanai's DMRG-CI in unoptimised orbitals. In Yanai's (28,32) space, orbital optimisation alone removes it. This suggests that the well in our reference comes at least partly from the orbitals, not only from m; it is an inference, not a test.
- **Do not use the ≈41 values as targets.** Blunt 2020 is listed as non-relativistic in [Mahajan 2021](https://doi.org/10.1021/acs.jctc.1c00371). Lei 2025 does include scalar relativity (sf-X2C) and still gives 40.9, so there the error lies elsewhere. For ANO-RCC-VTZP/DKH2 the comparable near-exact value stays 29(1) (X2C, 32e).
- **Lei 2025 mixes settings in its comparison.** Its "Ph-AFQMC 42.0" at F = 0 matches the 41.9 that Mahajan 2021 lists for BS1 with 52 electrons and a NOCI trial; fp-AFQMC in that same setting gives 31.0(6). Lei 2025 itself uses sf-X2C.
- **The three (28,32) SCF curves differ** (26.4, 22.4, 18.5 at F = 0). Basis differs for Yanai; Blunt and Lei quote the same ANO-RCC-VQZP basis, so the 3.9 gap between them may be scalar relativity (none in Blunt, sf-X2C in Lei).

## Attributions for review §4.3

- DMRG(32,28), m = 4000, 21.8 → Stein 2016.
- DMRG(26,44), −541.53853 / −541.58114 Eh, 26.7 → Barcza 2011.
- DMRG(32,62), m = 2400, 35.6 → [Kurashige 2009](https://doi.org/10.1063/1.3152576) (not read in full).

## In the review but not in Zotero

- [Malone 2022](https://doi.org/10.1021/acs.jctc.2c00934): ph-AFQMC towards the basis-set limit, 26.0(7) (32e) and 29(1) (52e).
- [Mahajan 2022](https://doi.org/10.1063/5.0087047) (not read in full): selected-CI trials in ph-AFQMC.
- [Mahajan 2025](https://doi.org/10.1021/acs.jctc.4c01314) (not read in full): AFQMC/CISD.
- [arXiv:2605.11257](https://doi.org/10.48550/arXiv.2605.11257), 2026 preprint: AFQMC/pt2CCSD gives 24.2(7) against fp-AFQMC 24.1(6) in BS1.
- [Evangelista 2014](https://doi.org/10.1063/1.4869192): argues that the bare core is at most mildly multireference.
- [Phung 2016](https://doi.org/10.1021/acs.jctc.6b00714) (not read in full): DMRG-CASPT2 benchmark.
- [Gunst 2018](https://doi.org/10.1021/acs.jctc.8b00098) (not read in full): T3NS.
- [Safari 2024](https://doi.org/10.26434/chemrxiv-2024-kj11f) (not read in full): FCIQMC-CASPT2, preprint of JCTC 21, 1029 (2025).

## Other recent work, optional

- [Nakagawa 2026](https://doi.org/10.48550/arXiv.2612.03802), December 2026 preprint: both isomers as CAS(26,32) DMRG tests. For bis(µ-oxo), all 20 runs from random or occupation-based starting MPS were spin-contaminated at D = 256 and 512.
- [Fasulo 2025](https://doi.org/10.1021/acs.jctc.4c01668): QM/MM NEVPT2 on hemocyanin, active spaces up to (16,12). Barrier 32.9 (NEVPT2) against 110.0 (M06-2X).
- [Kurashige 2014](https://doi.org/10.1063/1.4900878) (not read in full): DMRG-cu(4)-CASPT2, applied to {[Cu(NH₃)₃]₂O₂}²⁺.

## Folder clean-up

- Done 2026-12-08: the folder now holds the published Mahajan & Sharma 2021 (JCTC 17, 4786, [10.1021/acs.jctc.1c00371](https://doi.org/10.1021/acs.jctc.1c00371)) with its SI, in place of the arXiv preprint.
- The two SI files (Cramer 2006, Stańczak 2022) are separate journal-article entries; attaching them to the parent papers avoids duplicate citations.

Coverage: no citation index was available, so papers citing these were found by web search only. Except for Yanai 2010, Mahajan 2021 and the pages of Barcza 2011 read from Zotero, papers were read through an automatic summary of their full text; check exact numbers before reuse. Preprints from the last few weeks may be missing.
