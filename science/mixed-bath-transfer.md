# Hidden replacement: a four-symbol mixed-bath transfer

This instance combines the physical measurement constraint of
[Mixed-Bath-Feedback-Recovery](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery)
with this project's noisy-report model. A clean-optimal detector, followed by a noisy classical link, need not optimize the joint problem.

## Model and separation

One collision between receiver qubit $`S`$ and bath qubit $`E`$ uses

```math
U_{SE}=\frac{I-i\sqrt3\,\mathrm{SWAP}}2.
```

The bath and purifier $`P`$ begin in the normalized Bell state. The
helper measures the two outgoing registers with four effects $`M_y`$,
summing to identity, and sends $`y`$ through

```math
W(z\mid y)=\frac{\delta_{zy}}3+\frac16.
```

Independently of the data and measurement, the channel keeps the symbol
with probability $`1/3`$ and replaces it with a fresh uniform symbol
with probability $`2/3`$. Replacement is **hidden**. The receiver applies
a CPTP correction conditioned only on $`z`$. No bypass, extra report,
shared helper–receiver entanglement, reference access or postselection
is allowed. The score is the all-trial [entanglement fidelity](model.md#two-exact-objectives).

In the restricted model each effect must be separable over the physical
split $`E:P`$. For two qubits this is exactly the positive-partial-
transpose (PPT) condition on a positive effect. The basis change into
the orthogonal Pauli-error dilation is not in general local over that
split; the separability test cannot be moved to an arbitrary error basis.

| Measurement and report resource | All-trial entanglement fidelity | Status |
|---|---:|---|
| Independent Z/X detector, hidden replacement | 0.493125892865949 | Fixed-detector optimum over CPTP correction |
| Explicit four-effect separable detector, hidden replacement | 0.501259068720882 | Exact achievable witness |
| Separable detector, replacement flag revealed | 13/24 | Exact genie-assisted optimum and hidden-model upper bound |
| Arbitrary four-effect detector, hidden replacement | 0.551776695296637 | Exact unrestricted optimum |

The sister repository owns the [physical separability proof, exact witness and benchmark derivations](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery/blob/6f256504ebe788619119e01d895459f646aa9e2e/research/noisy-separable-feedback.md).
This page derives the noisy effective effects and unrestricted global
optimum independently of the separability assumption.

## Effective noisy effects

Using the ordered physical basis $`(00,01,10,11)`$ for the environment,
the collision isometry has environmental Kraus coordinates

```math
K_{ep}=\frac{\delta_{ep}I-i\sqrt3\lvert p\rangle\langle e\rvert}{2\sqrt2}.
```

The effective report effect is

```math
N_z=\sum_y W(z\mid y)M_y=\frac13M_z+\frac16I_4.
```

Direct contraction gives the normalized Choi branch

```math
\sigma_z=\sum_{a,b}\langle b|N_z|a\rangle
\lvert K_a\rangle\!\rangle\langle\!\langle K_b\rvert,
\qquad
\lvert K_a\rangle\!\rangle=(I\otimes K_a)\lvert\Phi_2\rangle.
```

Here $`a,b`$ enumerate the physical environment basis.
The branch trace is the probability of receiving $`z`$; the sum of
traces is one. Given unitary correction $`R_z`$, write
$`(v_z)_a=\mathrm{Tr}(R_z K_a)/2`$. Then

```math
F_e=\sum_z v_z^\dagger N_z v_z .
```

The identity contribution in $`N_z`$ remains even for a detector
outcome with very small intrinsic weight. It is not a free erasure flag,
nor can it be discarded. The unconditioned channel is
$`\mathcal N(\rho)=\rho/4+3I\mathrm{Tr}(\rho)/8`$.
In an orthonormal Choi basis defined by the quaternions
$`Q=(I,iX,iY,iZ)`$, its normalized Choi matrix is

```math
J=\mathrm{diag}(7,3,3,3)/16.
```

The prior is nonuniform, so the uniform classical coding theorem
is not the relevant finite-report optimum.

## Exact global optimum without separability

**Theorem.** For arbitrary four effects and arbitrary CPTP recovery
in this instance,

```math
F_{\mathrm{all}}^\star=\frac{6+\sqrt8}{16}.
```

The physical environment is a complete minimal purification of the
full-rank Choi state $`J`$. Thus arbitrary helper measurement gives
exactly the decompositions

```math
J_z=\sqrt J A_z\sqrt J,\qquad
A_z\succeq0,\quad \sum_z A_z=I_4.
```

The fixed environment basis change and transpose have been absorbed
into $`A_z`$; this step applies only to the unrestricted optimization.
The corrupted branch is $`\sigma_z=J_z/3+J/6`$. For a CPTP receiver,
the adjoint image of the Choi target is positive and trace one, as in
the [uniform converse](uniform-coding.md#proof-part-1-reduce-arbitrary-quantum-strategies-to-an-eigenvalue-payoff).
Relaxing the witness to any density matrix gives

```math
F_e\le\max_{\{A_z\}}\sum_z\lambda_{\max}
\left(\frac13\sqrt J A_z\sqrt J+\frac16 J\right).
```

### Reduction of the relaxed optimization to a projective detector

For each branch choose a maximizing unit vector $`u_z`$.
Fixing all four vectors, the part depending on the measurement
is, up to a factor of $`1/3`$,

```math
\max_{\{A_z\}}\sum_z \langle x_z|A_z|x_z\rangle,
\quad x_z=\sqrt J u_z.
```

This is a pure-state discrimination SDP. Let
$`\mathcal S=\mathrm{span}\{x_z\}`$. Work on that span since
the orthogonal subspace contributes nothing. The dual minimizes
the trace of $`D`$ subject to
$`D\succeq|x_z\rangle\langle x_z|`$ for every $`z`$.
Strict feasibility gives strong duality and attainment.
Every dual feasible $`D`$ is positive definite on $`\mathcal S`$
because the vectors span it. Thus $`D-|x_z\rangle\langle x_z|`$
has kernel dimension at most one. Complementary slackness forces
optimal compressed effects to have rank at most one.

Write the compressed effects as $`|g_z\rangle\langle g_z|`$
(possibly zero); they form a four-column tight frame on
$`\mathcal S`$. Its matrix is a row isometry. Complete the rows to
a four-by-four unitary matrix to obtain four orthonormal vectors
$`w_z`$ whose compressions are the $`g_z`$. The orthogonal PVM
$`A_z=|w_z\rangle\langle w_z|`$ has identical objective for the
fixed witnesses. Thus the joint relaxed maximum can use a rank-one
PVM achieving at least the value of any initial effect/witness pair.
Maximizing the witnesses again cannot decrease it.

### Evaluate the relaxed optimum

For a unit basis vector $`w`$ let $`s=|\langle I|w\rangle|^2`$,
where $`|I\rangle`$ denotes the first quaternion Choi coordinate.
The largest eigenvalue of its report branch is

```math
\lambda(s)=\frac{8+4s+\sqrt{16s^2+64s+1}}{96}.
```

Subtract $`I_4/32`$ from the branch. The remainder is the
positive sum of $`|I\rangle\langle I|/24`$ and
$`\sqrt J|w\rangle\langle w|\sqrt J/3`$. The trace and determinant
on their at-most-two-dimensional support give the displayed
quadratic-root expression; all other eigenvalues equal the
subtracted constant.

The radical is strictly concave on $`[0,1]`$ (the sign of the second
derivative is the sign of $`4\cdot16\cdot1-64^2\lt0`$).
For an orthonormal basis $`\sum_z s_z=1`$, hence

```math
\sum_z\lambda(s_z)\le4\lambda(1/4)=\frac{6+\sqrt8}{16}.
```

Use a real four-by-four Hadamard basis divided by two in the
quaternion coordinates. Every vector has first-coordinate
magnitude $`1/2`$. Each corrupted branch is real symmetric in those
coordinates and has a real normalized top eigenvector.
The corresponding real unit quaternion is unitary because

```math
(a I+i\mathbf b\cdot\boldsymbol\sigma)^\dagger
(a I+i\mathbf b\cdot\boldsymbol\sigma)
=(a^2+\|\mathbf b\|^2)I.
```

Its normalized Choi vector is a realizable receiver score witness
by applying the inverse unitary. The relaxation is therefore tight.

## A constructive physically separable threshold witness

The sister's analytic construction can be reproduced here by the
effective-effect score. Set

```math
a=\tfrac13,\quad h=\tfrac{213-71i}{1000},\quad b=\tfrac{272}{1000},
\quad
M=\begin{pmatrix}a&h&h&0\\h^*&a&b&h^*\\h^*&b&a&h^*\\0&h&h&a\end{pmatrix}.
```

For $`k=0,1,2`$ let $`\theta_k=2\pi k/3`$ and
$`D_k=\mathrm{diag}(1,e^{-i\theta_k},e^{i\theta_k},1)`$.
The effects and receiver unitaries are

```math
\begin{aligned}
M_k&=\tfrac{999}{1000}D_kMD_k^\dagger+\tfrac{I_4}{4000},&
M_3&=\tfrac{I_4}{4000},\\
R_k&=\frac{13I+7i(\cos\theta_k X+\sin\theta_k Y)}{\sqrt{218}},&
R_3&=I.
\end{aligned}
```

Every effect is positive and PPT in the physical basis; the local
cyclic conjugates sum correctly to identity, as the
[canonical proof](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery/blob/6f256504ebe788619119e01d895459f646aa9e2e/research/noisy-separable-feedback.md)
shows. Substituting into the all-report score gives exactly

```math
F_e=\frac{370020371}{872000000}
+\frac{19363617\sqrt3}{436000000}
>\frac{6829624067}{13625000000}>\frac12.
```

The first strict comparison uses $`\sqrt3>433/250`$, established
by squaring positive rationals. The
[canonical exact verifier](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery/blob/6f256504ebe788619119e01d895459f646aa9e2e/verification/verify_noisy_separable_feedback.py)
checks this symbolic result. A [local numerical transfer check](../verification/README.md)
reconstructs Choi branches in both coordinates.

The clean optimum $`3/4`$ from physically separable detection
cannot simply be multiplied by a label transmission probability.
Revealing the replacement flag would instead give
$`(1/3)(3/4)+(2/3)(7/16)=13/24`$, an upper bound for the hidden
model. The witness beats the independent Z/X detector even with
optimized CPTP correction. This is a finite-instance separation:
the exact separable optimum, an LOCC implementation of the
separable effects, half-diamond optimality, a general noise
parameter bound, and a new rate theorem are not claimed.
