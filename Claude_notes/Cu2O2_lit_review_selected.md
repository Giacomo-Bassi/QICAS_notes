# Cu₂O₂²⁺: selected literature data

Selected from [`07_CopperOx_literature_review.md`](07_CopperOx_literature_review.md). Energies relative to the peroxo (F = 100 %), in kcal mol⁻¹. F = 0 is bis(µ-oxo). Positive means the peroxo is more stable. "–" means not reported or not extracted. Methods that add dynamical correlation to an active space (CASPT2, RASPT2, NEVPT2, CT) are left out here; they are in the full review.

## 1. Near-exact reference

| Method | Space | Basis, relativity | F = 0 | 20 | 40 | 60 | 80 | Source |
|---|---|---|---|---|---|---|---|---|
| fp-AFQMC (closest to our setup) | 32e correlated, (32e,158o) | ANO-RCC TZ, X2C | **29(1)** | – | – | – | – | [M21-fp] |
| fp-AFQMC | 32e correlated, (32e,108o) | BS1 (Cu ECP) | **24.1(6)** | 16.5(6) | 9.6(6) | 4.3(6) | −0.6(6) | [M21-fp] ᶜ |

ᶜ Intermediate points computed from the absolute energies in SI Table 4 (±0.7 mEₕ each, 1 Eₕ = 627.5095 kcal mol⁻¹). The F = 0 value is the published one.

- **ANO-RCC TZ basis:** Cu 6s5p3d2f1g, O 4s3p2d1f. That is 178 functions, the same number as in our ANO-RCC-VTZP runs. Our runs use DKH2 instead of X2C.
- **ANO-RCC TZ frozen core:** 20 orbitals (Cu 1s2s2p3s3p, O 1s), which leaves 158.
- **BS1:** Stuttgart ECP and its basis on Cu, ANO 4s3p2d on O. Relativity enters only through the ECP. Cu 3s3p and O 1s are frozen, which leaves 108 orbitals. Compare this value only with other BS1 results, not with our runs.
- **Shape of the BS1 curve:** it falls smoothly from F = 0 to F = 60. F = 80 and F = 100 are equal within the error, so the curve is flat at the peroxo end.

## 2. Active space only

| Method | Space | Basis, relativity | F = 0 | 20 | 40 | 60 | 80 | Source |
|---|---|---|---|---|---|---|---|---|
| CASSCF | (16,14) | BS1 (Cu ECP) | 0.2 | −7.2 | −12.7 | −16.3 | −14.0 | [C06] |
| DMRG-CI, orbitals not optimised | (28,32) | large ANO ᵃ | −12.8 | −20.9 | −21.5 | −16.7 | −10.0 | [Y10-CT] |
| DMRG-SCF | (28,32) | large ANO ᵃ | 26.4 | 17.9 | 11.0 | 5.1 | 1.1 | [Y10-CT] |
| DMRG-SCF, entropy-selected space | (32,28) | Cu ECP / O ANO-S | 21.8 ᵇ | – | – | – | – | [S16-autoCAS] |

ᵃ Cu 8s7p5d3f2g, O 5s4p3d2f. The paper mentions no scalar-relativistic treatment.
ᵇ Extrapolated in m. The unextrapolated gap is 24.7; the intermediate points are only plotted.

- **CASSCF(16,14), reference:** fp-AFQMC in BS1, 24.1(6) at F = 0. CASSCF(16,14) is 23.9 too low there and has a spurious minimum of −16.3 at F = 60, where fp-AFQMC gives 4.3(6).
- **CASSCF(16,14), missing from the space:** the Cu 4d shell, which the (28,32) space includes (Cu 3d4d and O 2p3p).
- **Link to our runs:** our (16e,14o) CASSCF has the same curve shape in ANO-RCC-VTZP/DKH2 (`03_findings.md` §32).
- **DMRG-CI against DMRG-SCF:** same space and same basis, only the orbitals change. Orbital optimisation raises F = 0 by 39.2 and removes the spurious well, so the DMRG-SCF curve falls monotonically to the peroxo.
- **No near-exact value in the large ANO basis.** The (28,32) rows show the effect of the orbitals; they are not a test against fp-AFQMC.
- **Entropy-selected (32,28):** the closest precedent for QICAS on this molecule. Single-orbital entropies from a partially converged DMRG(48,36)-SCF select the space: orbitals below 1 % of the largest entropy are dropped, the same eight at every F. The orbitals are then optimised for the energy. In QICAS the entropies drive the orbital optimisation itself.

Plot: [`figures/Cu2O2_literature_curves.png`](figures/Cu2O2_literature_curves.png)

## Sources

- **[M21-fp]** A. Mahajan, S. Sharma, *J. Chem. Theory Comput.* **17**, 4786 (2021). DOI: [10.1021/acs.jctc.1c00371](https://doi.org/10.1021/acs.jctc.1c00371)
- **[Y10-CT]** T. Yanai, Y. Kurashige, E. Neuscamman, G. K.-L. Chan, *J. Chem. Phys.* **132**, 024105 (2010). DOI: [10.1063/1.3275806](https://doi.org/10.1063/1.3275806)
- **[C06]** C. J. Cramer, M. Włoch, P. Piecuch, C. Puzzarini, L. Gagliardi, *J. Phys. Chem. A* **110**, 1991 (2006). DOI: [10.1021/jp056791e](https://doi.org/10.1021/jp056791e)
- **[S16-autoCAS]** C. J. Stein, M. Reiher, *J. Chem. Theory Comput.* **12**, 1760 (2016). DOI: [10.1021/acs.jctc.6b00156](https://doi.org/10.1021/acs.jctc.6b00156)
