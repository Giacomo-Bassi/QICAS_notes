## 4.2.2 The QICAS algorithm

> Builds on [[Orbital_RDM]] (one-orbital RDM $\rho_i$, Eq. 1.43) and [[Cost_Function]] (cost function $F_{\mathrm{QI}}$, Eq. 4.12; workflow, Figure 4.4).

We now present the quantum information-assisted complete active space optimization (QICAS) algorithm. Figure 4.4 shows QICAS as a subroutine used as a post-HF treatment to prepare the active space. The QICAS block consists of three steps:

1. **Approximate correlated state.** Taking into account all initial orbitals and all electrons, a low-bond-dimension MPS ground state is computed with a partially converged DMRG run.
2. **Particle RDMs.** From (i), the 1- and 2-RDMs $\gamma$ and $\Gamma$ are computed.
3. **Orbital optimization.** The entropy-based cost function $F_{\mathrm{QI}}(\mathcal{B})$ is minimized, and the minimizer is returned as the QICAS-optimized orbitals.

After QICAS, the optimized orbitals contain a proposed partition into active and non-active orbitals. They can be used directly for a CASCI calculation, or as a starting point for CASSCF.

---

### Step (i): estimating the out-of-CAS correlation with a low-$m$ MPS

Step (i) is the crucial step: it estimates the out-of-CAS correlation by explicitly correlating all orbitals on the same footing. For a CAS wave function, the entropy of the reduced state $\rho_i$ of every non-active orbital is zero by construction, since

$$
\rho_i = |0\rangle\langle 0| \;\;\text{(virtual orbitals)}, \qquad
\rho_i = |{\uparrow\downarrow}\rangle\langle{\uparrow\downarrow}| \;\;\text{(core orbitals)} .
$$

To estimate the correlation lost by assuming an active space, one must therefore go beyond CAS wave functions. Ideally, this information would come from a full CI wave function containing all orbital correlation. That is computationally intractable, however, and would defeat the purpose of a CAS scheme. What is needed is an **inexpensive estimate that correlates all orbitals democratically**, with an accuracy that can be tuned systematically.

For this purpose, a low-bond-dimension ($m$) MPS ansatz is adopted, similar to the AutoCAS scheme [195]. The underlying intuition is that the quantum state converges to a decent quality faster than the energy [216], and therefore provides a good estimate of the orbital correlation.

> *Figure 4.5:* HF-QICAS-CASCI(8,8) energy for C$_2$ in the cc-pVDZ basis at $R = 1.243$ Å versus the bond dimension $m$ of the MPS ground state $|\Psi_0\rangle$. The HF-CASSCF energy is plotted as a reference.

Figure 4.5 shows the performance of QICAS, evaluated by a subsequent CASCI calculation, as a function of the bond dimension $m$ of the trial wave function:

- With higher $m$, QICAS performs better, as shown by a lower CASCI energy with the QICAS-optimized orbitals.
- The QICAS-CASCI energy quickly approaches its lower bound, the CASSCF energy, for $m \gtrsim 80$. At $m = 80$, the error of QICAS-CASCI relative to CASSCF is already only about **1.4 mHa**.

---

### Step (ii): orbital RDMs from particle RDMs

Step (ii) shows how few ingredients are needed to compute the QI-based cost function. Since each orbital can be occupied by at most two electrons of opposite spin, computing the single-orbital reduced states only requires partial information from the 1- and 2-RDMs $\gamma$ and $\Gamma$. Their elements for the (approximate) ground state $|\Psi_0\rangle$ are two-point and four-point correlation functions, respectively. Barred indices denote spin-down ($\downarrow$) and unbarred indices spin-up ($\uparrow$):

$$
\begin{aligned}
\gamma^{i}_{j} &= \langle\Psi_0| f^{\dagger}_{i\uparrow} f_{j\uparrow} |\Psi_0\rangle , &
\gamma^{\bar{i}}_{\bar{j}} &= \langle\Psi_0| f^{\dagger}_{i\downarrow} f_{j\downarrow} |\Psi_0\rangle , \\[4pt]
\Gamma^{ij}_{kl} &= \langle\Psi_0| f^{\dagger}_{i\uparrow} f^{\dagger}_{j\uparrow} f_{l\uparrow} f_{k\uparrow} |\Psi_0\rangle , &
\Gamma^{i\bar{j}}_{k\bar{l}} &= \langle\Psi_0| f^{\dagger}_{i\uparrow} f^{\dagger}_{j\downarrow} f_{l\downarrow} f_{k\uparrow} |\Psi_0\rangle , \\[4pt]
\Gamma^{\bar{i}j}_{\bar{k}l} &= \langle\Psi_0| f^{\dagger}_{i\downarrow} f^{\dagger}_{j\uparrow} f_{l\uparrow} f_{k\downarrow} |\Psi_0\rangle , &
\Gamma^{\bar{i}\bar{j}}_{\bar{k}\bar{l}} &= \langle\Psi_0| f^{\dagger}_{i\downarrow} f^{\dagger}_{j\downarrow} f_{l\downarrow} f_{k\downarrow} |\Psi_0\rangle .
\end{aligned}
\tag{4.34}
$$

The spin symmetry of the ground state requires all non-spin-preserving correlation functions to vanish. The orbital RDM $\rho_i$ is diagonal in the occupation basis $\{|0\rangle_i, |{\uparrow}\rangle_i, |{\downarrow}\rangle_i, |{\uparrow\downarrow}\rangle_i\}$, and its eigenvalues follow from the particle RDMs [62, 119]:

$$
\begin{aligned}
\rho_i |0\rangle_i &= \big(1 - \gamma^{i}_{i} - \gamma^{\bar{i}}_{\bar{i}} + \Gamma^{i\bar{i}}_{i\bar{i}}\big) |0\rangle_i \equiv \lambda^{(i)}_0 |0\rangle_i , \\
\rho_i |{\uparrow}\rangle_i &= \big(\gamma^{i}_{i} - \Gamma^{i\bar{i}}_{i\bar{i}}\big) |{\uparrow}\rangle_i \equiv \lambda^{(i)}_1 |{\uparrow}\rangle_i , \\
\rho_i |{\downarrow}\rangle_i &= \big(\gamma^{\bar{i}}_{\bar{i}} - \Gamma^{i\bar{i}}_{i\bar{i}}\big) |{\downarrow}\rangle_i \equiv \lambda^{(i)}_2 |{\downarrow}\rangle_i , \\
\rho_i |{\uparrow\downarrow}\rangle_i &= \Gamma^{i\bar{i}}_{i\bar{i}} |{\uparrow\downarrow}\rangle_i \equiv \lambda^{(i)}_3 |{\uparrow\downarrow}\rangle_i .
\end{aligned}
\tag{4.35}
$$

These are the diagonal entries of Eq. (1.43), with $\langle \hat{n}_{i\uparrow}\rangle = \gamma^{i}_{i}$, $\langle \hat{n}_{i\downarrow}\rangle = \gamma^{\bar{i}}_{\bar{i}}$ and $\langle \hat{n}_{i\uparrow}\hat{n}_{i\downarrow}\rangle = \Gamma^{i\bar{i}}_{i\bar{i}}$.

For readability, the dependence of $\rho_i$, $\gamma$ and $\Gamma$ on the orbital basis $\mathcal{B}$ is left implicit. Denoting by $\mathcal{N}$ the set of non-active orbitals, the cost function becomes

$$
F_{\mathrm{QI}}(\mathcal{B}) = -\sum_{i \in \mathcal{N}} \sum_{k=0}^{3} \lambda^{(i)}_k \log \lambda^{(i)}_k .
\tag{4.36}
$$

To evaluate $F_{\mathrm{QI}}(\mathcal{B}')$ in another orbital basis $\mathcal{B}'$, one simply

1. rotates $\gamma$ and $\Gamma$ to the basis $\mathcal{B}'$,
2. computes the orbital-RDM eigenvalues via Eq. (4.35), and
3. evaluates Eq. (4.36).

**The particle RDMs therefore need to be computed only once, in the initial orbital basis.**

---

### Step (iii): minimization of $F_{\mathrm{QI}}$

The results in this section use a **gradient-free** optimization method. Appendix C develops a quasi-Newton scheme based on the analytic gradient and the diagonal of the Hessian of the cost function. The corresponding Python code is publicly available [217].

The target minimization problem is

$$
\mathcal{B}^{*} = \operatorname*{arg\,min}_{\mathcal{B}} F_{\mathrm{QI}}(\mathcal{B}) .
\tag{4.37}
$$

#### Parametrization

The manifold of orbital bases is parametrized by an orthogonal transformation $U$ acting on the initial basis $\mathcal{B}^{(0)} = \{\phi_i\}$:

$$
\tilde{\phi}_i = \sum_j U_{ij}\, \phi_j .
\tag{4.38}
$$

This establishes a one-to-one correspondence between the group of orthogonal matrices of order $D$ and the set of real orbital bases. Orthogonal matrices can be parametrized as exponentials of antisymmetric matrices,

$$
U \equiv \exp(X) = \mathbb{1} + X + \tfrac{1}{2} X^{2} + \cdots, \qquad X^{T} = -X .
\tag{4.39}
$$

Solving (4.37) is thus reduced to optimizing the $D(D-1)/2$ independent parameters $X_{ij}$.

#### Redundant rotations

The CASCI energy is invariant under the so-called *redundant* rotations, i.e., rotations within the core subspace and within the virtual subspace, separately. In contrast, $F_{\mathrm{QI}}(\mathcal{B})$ is explicitly **not** invariant under rotations within the non-active space. This creates an apparent mismatch between the two quantities:

- including all rotations may spend effort on rotations that are redundant for the energy;
- ignoring them may prevent reaching the true minimum of $F_{\mathrm{QI}}(\mathcal{B})$ and so affect the accuracy of the optimized active space.

This cost–accuracy trade-off is common to many methods. Two strategies serve as a guide:

| Use case | Rotations included | Suitable for |
|---|---|---|
| QICAS → CASCI, high accuracy of the active space desired | all orbital rotations | small systems |
| QICAS → starting orbitals for CASSCF | non-redundant only (core–active, active–virtual, core–virtual) | orbital space much larger than the target active space |

#### Sequential Jacobi rotations

The elements $X_{ij}$ are optimized sequentially. Each step applies a two-orbital (Jacobi) rotation between orbitals $i$ and $j$ to the current basis:

$$
J^{(ij)}(X_{ij}) =
\begin{pmatrix}
1 &        &               &        &              &        &   \\
  & \ddots &               &        &              &        &   \\
  &        & \cos X_{ij}   & \cdots & \sin X_{ij}  &        &   \\
  &        & \vdots        & \ddots & \vdots       &        &   \\
  &        & -\sin X_{ij}  & \cdots & \cos X_{ij}  &        &   \\
  &        &               &        &              & \ddots &   \\
  &        &               &        &              &        & 1
\end{pmatrix} ,
\tag{4.40}
$$

with the $\cos/\sin$ entries in rows and columns $i$ and $j$. After each element of $X$ is optimized, $\gamma$ and $\Gamma$ are updated and the rotation is recorded. The final orthogonal matrix is the product of the recorded Jacobi rotations,

$$
U^{*} = \prod_{n=1}^{N_{\mathrm{cycle}}} \prod_{(i,j)} J^{(ij)}\big(X^{(n)}_{ij}\big)\, U_0 ,
\tag{4.41}
$$

where $N_{\mathrm{cycle}}$ is the number of passes over the list of relevant parameters, and $U_0$ is the initial orthogonal matrix (identity or random).

#### Algorithm

1. Shuffle the orbital indices $L = \{1, 2, \dots, D\}$ to obtain $L' = \{d_1, d_2, \dots, d_D\}$.
2. For each pair $i, j \in L'$: if $i \in \mathcal{N}$ **or** $j \in \mathcal{N}$, proceed to step 3. (To ignore rotations within the non-active space, replace "or" with "exclusive or".)
3. Line search for the angle:
   - scan $X_{ij} \in [0, \pi]$ in steps of $10^{-2}$, evaluate $F_{\mathrm{QI}}\big(J^{(ij)}(X_{ij})\big)$, and find the minimizer $X^{*}_{ij}$;
   - refine in $[X^{*}_{ij} - 10^{-2},\, X^{*}_{ij} + 10^{-2}]$ in steps of $10^{-4}$;
   - if the improvement $F_{\mathrm{QI}}(0) - F_{\mathrm{QI}}\big(J^{(ij)}(X^{*}_{ij})\big) > \varepsilon_1$, rotate $\gamma$ and $\Gamma$ by $J^{(ij)}(X^{*}_{ij})$ and update $U \leftarrow J^{(ij)}(X^{*}_{ij})\, U$.
4. Repeat steps 1–3 for $N_{\mathrm{cycle}}$ cycles, or until the improvement in $F_{\mathrm{QI}}$ over a cycle is smaller than $\varepsilon_2$.

On termination, $U^{*} = U$.

> **Editorial notes**
> - Step 2 with plain "or" skips active–active pairs. This is consistent: a rotation within the active space acts only on the active subsystem, so it leaves the reduced states $\rho_i$ of non-active orbitals, and hence $F_{\mathrm{QI}}$, unchanged.
> - Step 2 with "exclusive or" keeps only active–non-active pairs, i.e., core–active and active–virtual. This **excludes core–virtual rotations**, whereas the table above lists core–virtual among the non-redundant rotations to keep. Worth checking which convention the implementation actually uses before writing the paper.

---

### Computational scaling

- **MPS/DMRG step.** DMRG scales polynomially with the number of orbitals $D$ and the bond dimension $m$ [218]. Since the DMRG run is not fully converged, a further cost reduction (e.g., a lower prefactor) is expected.
- **Orbital optimization.** If redundant rotations are ignored, QICAS and CASSCF have formally the same complexity. The exhaustive minimization described above is a rather expensive implementation. With the Newton-type method (next section / Appendix C), the cost is comparable to CASSCF. The dominant costs are exponentiating the antisymmetric matrix into an orthogonal matrix and rotating the rank-4 tensor $\Gamma$. CASSCF must likewise rotate a rank-4 tensor, the two-electron (Coulomb) integrals.
- **Key advantage over CASSCF.** The QICAS orbital optimization requires **no energy or energy-gradient evaluations**. In CASSCF, orbital rotations are guided by the energy gradient, and after each rotation the CI problem in the updated active space must be solved again (one macro-iteration). In QICAS, the rotations are guided entirely by the orbital correlation encoded in $\gamma$ and $\Gamma$, and the CI problem is solved only once, after the orbitals are fully optimized (when QICAS is followed by CASCI).

QICAS is therefore expected to fare better than CASSCF for large active spaces, which are themselves treated with basis-dependent ansätze such as MPS.
