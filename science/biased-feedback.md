# Biased dephasing: an optimal coherent detector

A canonical error record is not always the best record to send through a noisy report link. The uniform orthogonal-error theorem does not extend to arbitrary priors, even for one qubit and one classical report bit. For biased dephasing we can solve the full optimization with a binary-input reporting channel.

## Model and the exact asymmetric-channel law

The noise is the supplied isometry

```math
V=\sqrt p\,I\otimes |0\rangle+\sqrt{1-p}\,Z\otimes |1\rangle,
\qquad \tfrac12\le p\le1 .
```

Thus the unrecovered system channel applies the phase flip with probability $`1-p`$. Both environmental levels belong to the helper. The data receiver gets only the output of one fixed binary-input, finite-output classical channel $`W`$. Write

```math
a_z=W(z\mid0),\qquad b_z=W(z\mid1),\qquad u=2p-1.
```

The helper may perform any measurement and any classical encoding into the binary channel input. These together define two effects $`E,I-E`$ with $`0\preceq E\preceq I`$ on the environment. The receiver may perform an arbitrary outcome-dependent quantum channel. The prior and the link are known. Every trial counts; there is no quantum link, independent bypass, free second report, shared helper–receiver entanglement, or postselection.

**Theorem.** Let $`t_z(x)=(a_z+b_z)/2+u(a_z-b_z)x/2`$. The optimal all-trial entanglement fidelity and minimum half-diamond distance from the identity are

```math
\boxed{
F^\star=\frac12\left[1+\max_{-1\le x\le1}
\sum_z\sqrt{t_z(x)^2-4p(1-p)a_zb_z}\right],
\qquad \delta^\star=1-F^\star .
}
```

The single-variable optimization is concave, and no optimization of a general detector or receiver channel is necessary. The expression is valid for asymmetric output probabilities, with no assumed relation between the two rows of the reporting channel.

The effect need not extract the Pauli label. A rank-one projective measurement in the environment's $`YZ`$ plane and a correcting phase rotation for each reported symbol attain both metrics. In particular, the correction preserves the full unknown data state up to the stated uniform error, even when the input is entangled with a reference.

### Converse

Let $`D=\operatorname{diag}(p,1-p)`$, and put $`B_z=a_zE+b_z(I-E)`$. The normalized Choi vectors of $`I`$ and $`Z`$ are orthogonal. Let $`J`$ be the isometry identifying the two environmental coordinates with these two Choi vectors. The subnormalized reference–data state for a report $`z`$ is

```math
\rho_z=J\sqrt D\, B_z^{\mathsf T}\sqrt D\,J^\dagger .
```

For the receiver channel $`\mathcal R_z`$, its fidelity score is the positive operator $`(\mathrm{id}\otimes\mathcal R_z^\dagger)(\Phi_2)`$, where $`\Phi_2`$ is the normalized maximally entangled density operator. Its trace is one, because the receiver channel preserves trace. Therefore

```math
F_e\le \sum_z\lambda_{\max}(\sqrt D\, B_z^{\mathsf T}\sqrt D).
```

Transposition does not affect the eigenvalues here. This is a convex function of the effect $`E`$, so its maximum over the compact convex interval of effects is attained at a projection: every effect is a convex combination of its spectral threshold projections.

For $`E=0`$ or $`E=I`$, the report is independent of the environmental error and the upper bound is $`p`$. For a rank-one projection take

```math
x=\operatorname{Tr}(EZ)\in[-1,1].
```

Each weighted matrix has trace $`t_z(x)`$ and determinant $`p(1-p)a_zb_z`$, since $`B_z`$ has eigenvalues $`a_z,b_z`$. Consequently its largest eigenvalue is

```math
\lambda_{\max}(\sqrt D\, B_z^{\mathsf T}\sqrt D)
=\frac{t_z(x)+\sqrt{t_z(x)^2-4p(1-p)a_zb_z}}2 .
```

The traces add to one. The function $`t\mapsto\sqrt{t^2-c}`$ is concave on $`t\ge\sqrt c`$ for $`c\ge0`$ (with the constant-$`c=0`$ case linear). Summation and the affine dependence of $`t_z`$ on $`x`$ prove concavity, including boundary cases by continuity. Rank-zero and rank-two effects cannot exceed the rank-one optimum: at either endpoint the receiver is free to correct the more likely error regardless of the report, attaining at least $`p`$.

Finally, every recovered channel $`\mathcal C`$ satisfies

```math
\frac12\|\mathcal C-\mathrm{id}\|_\diamond
\ge 1-F_e(\mathcal C)
```

by applying the channel to half a maximally entangled state and testing its overlap with that state. This lower bound on the worst-case channel error applies to all the allowed measurement and recovery strategies.

### Constructive attainment

For any chosen $`x`$, define $`\alpha=\sqrt{(1+x)/2}`$, $`\beta=\sqrt{(1-x)/2}`$. Measure the environment in the orthonormal basis

```math
|e_0\rangle=\alpha|0\rangle+i\beta|1\rangle,
\qquad
|e_1\rangle=\beta|0\rangle-i\alpha|1\rangle .
```

The two subnormalized data Kraus operators are

```math
K_0=\sqrt p\,\alpha I-i\sqrt{1-p}\,\beta Z,
\qquad
K_1=\sqrt p\,\beta I+i\sqrt{1-p}\,\alpha Z.
```

Each is proportional to a unitary; its squared norm is independent of the unknown data. The report $`z`$ mixes these two maps with weights $`a_z,b_z`$. On the off-diagonal element $`\rho_{01}`$ it acts through the complex multiplier

```math
g_z(x)
=\frac{u(a_z+b_z)+x(a_z-b_z)}2
-i\sqrt{p(1-p)}\sqrt{1-x^2}(a_z-b_z).
```

The diagonal elements have common weight $`t_z(x)`$ and the off-diagonal coefficient obeys the exact identity

```math
|g_z(x)|^2=t_z(x)^2-4p(1-p)a_zb_z .
```

Rotate the receiver's qubit about $`Z`$ by the phase that removes $`\arg g_z(x)`$ (any phase suffices if this multiplier is zero). Summing all reports gives a dephasing channel with nonnegative coherence multiplier

```math
L(x)=\sum_z |g_z(x)|.
```

As a normalized channel this is the mixture of $`I`$ and $`Z`$ with phase-flip probability $`(1-L(x))/2`$. Thus its entanglement fidelity is $`(1+L(x))/2`$, and its half-diamond distance is exactly $`(1-L(x))/2`$: a Pauli mixture gives the matching upper bound by convexity, while the Choi Bell test gives the lower bound. Choosing a maximizer $`x`$ attains the simultaneous optimum above.

The same proof holds for a higher-dimensional balanced Hermitian unitary $`Z`$ (eigenvalues $`+1`$ and $`-1`$, zero trace), with the data correction a phase rotation generated by that unitary. No assertion for a nonorthogonal pair of unitaries is needed.

### Is a coherent basis required?

The endpoints $`x=\pm1`$ are exactly the error-label measurement with its two possible deterministic encodings into the report channel. A constant encoding cannot beat the larger endpoint; arbitrary randomized encoding is a convex mixture of these possibilities, and arbitrary receiver channels cannot beat the maximum posterior choice for the resulting diagonal Choi matrices.

Hence an interior value improves strictly over **every error-label-first strategy** precisely when the maximum of $`L(x)`$ exceeds both endpoint values. The one-dimensional concave objective determines this directly. If at least one output has $`a_zb_z\gt 0`$ and $`a_z\ne b_z`$, and $`1/2\lt p\lt 1`$, that term is strictly concave on the interior; the maximum is unique except in degenerate cases. A strict interior maximizer is then a genuine coherent-basis advantage. After omitting constant terms, an interior maximizer in the differentiable case can be found by solving

```math
L'(x)=\sum_z
\frac{u(a_z-b_z)t_z(x)}{2\sqrt{t_z(x)^2-4p(1-p)a_zb_z}}=0
```

or by checking endpoints. Zero-probability outputs may be omitted; use the appropriate one-sided derivative at a singular endpoint.

A useful check is an erasure link: common outputs with identical likelihoods contribute a constant in $`x`$, and perfectly distinguishing outputs contribute linear terms whose slopes cancel in the sum. Thus the coherent gain can vanish even for a nontrivial noisy report. Asymmetry can also select an endpoint. For example, at $`p=0.9`$ and rows $`a=(1/5,4/5)`$, $`b=(1,0)`$, the maximizing choice is $`x=-1`$ and the optimum fidelity is $`0.98`$: one transmits the more likely identity error through the deterministic row and diagnoses the rarer phase error on the exclusive output. The concave objective has a strictly negative right derivative at $`x=-1`$ here.

## Binary symmetric report: a closed formula

For a binary symmetric channel with crossover $`\epsilon\in[0,1/2]`$, the two weighted determinants agree and the two traces sum to one. By concavity, $`x=0`$ attains the maximum. Put $`b=1-2\epsilon`$. The closed answer is

```math
\boxed{
F^\star=\frac{1+\sqrt{(2p-1)^2+4p(1-p)b^2}}{2},
\qquad
\delta^\star=\frac{1-\sqrt{1-16p(1-p)\epsilon(1-\epsilon)}}2 .
}
```

This is attained by a single $`Y`$-basis environment measurement, one noisy report bit, and the corresponding calibrated $`Z`$ rotation. There are no extra syndrome bits or rejected outcomes.

By contrast, error-label-first measurement followed by any encoder and decoder has

```math
F_{\rm label}=\max\{p,1-\epsilon\},
\qquad \delta_{\rm label}=\min\{1-p,\epsilon\}.
```

The two strategies use the same physical channel and the same report link. The inequality is strict for $`1/2\lt p\lt 1`$ and $`0\lt \epsilon\lt 1/2`$: the squared coherence multiplier of the coherent solution exceeds both $`(2p-1)^2`$ and $`(1-2\epsilon)^2`$. At uniform prior $`p=1/2`$, perfect report $`\epsilon=0`$, fully noisy report $`\epsilon=1/2`$, or deterministic error $`p=1`$, equality is restored, as expected.

Examples:

| Identity-error probability $`p`$ | Report crossover $`\epsilon`$ | Label-first half-diamond error | Coherent optimum half-diamond error |
| ---: | ---: | ---: | ---: |
| 0.75 | 0.25 | 0.25 | 0.169281086117 |
| 0.99 | 0.01 | 0.01 | 0.000392193816 |

Writing $`q=1-p`$ and taking $`q,\epsilon\to0`$ jointly through positive values,

```math
\delta^\star=4q\epsilon(1+O(q+\epsilon)),
\qquad \delta_{\rm label}=\min\{q,\epsilon\}.
```

The coherent detector converts weak phase noise into small opposite rotations rather than rare large Pauli corrections. A corrupted report consequently has a smaller effect on the data. This is a finite-use multiplicative suppression in the stated model, not a claim about a fault-tolerance threshold, physical detector depth, or an arbitrary environment interaction.

## Relationship to the uniform and many-use results

Uniform error probabilities remove this gain for the unrestricted class of orthogonal unitary errors: the [uniform coding theorem](uniform-coding.md) shows that even an arbitrary joint detector then cannot beat ordinary classical coding. With biased errors the detector can outperform canonical error labels at finite block length; the [rate and finite-block bounds](rate.md) show that the first-order asymptotic report rate nevertheless remains the entropy rate divided by the classical capacity, and give a strong converse below that threshold.

The basis choice is related to the established random-unitary/environment-assisted correction and no-knowledge feedback principles. The new claim here is the exact optimization over all effects and receiver channels under the same noisy finite classical link, with a strict comparison to error-label-first feedback. The assumed pure dilation and coherent detector access are essential: if the bath is already irreversibly dephased in the error-label basis, this construction is not available.
