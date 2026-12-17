# Model and performance criteria

[Scientific account](README.md) · [Uniform-error coding theorem](uniform-coding.md) · [Biased dephasing](biased-feedback.md) · [Asymptotic rates](rate.md)

## Physical setting

A known noise dilation acts on a data system of dimension $`d`$. The receiver obtains its output system $`D`$; a helper obtains the **entire** purifying environment $`E`$. This differs from receiving a randomly sampled *classical* error label: the environment is available as a quantum register until the helper chooses its measurement. The helper sends one message through a known finite classical channel, whose output alone is delivered to the receiver. The receiver then tries to restore the data, preserving its correlations with any inaccessible reference $`R`$.

The dilation is a supplied random-unitary isometry:

```math
V|\psi\rangle=\sum_{i=1}^r\sqrt{p_i}\,U_i|\psi\rangle_D\otimes |i\rangle_E,
\qquad
\sum_i p_i=1,\quad p_i\geq0.
```

Each $`U_i`$ is a known unitary on the same $`d`$-dimensional data space. We assume Hilbert–Schmidt orthogonality, $`\operatorname{Tr}(U_i^\dagger U_j)=d\,\delta_{ij}`$, except where expressly discussed as a limitation. Hence $`1\leq r\leq d^2`$. The principal uniform theorem sets $`p_i=1/r`$. The biased dephasing theorem sets $`d=r=2`$, $`U_1=I`$, $`U_2=Z`$ and probabilities $`p,1-p`$.

The unread channel is $`\mathcal N(\rho)=\sum_i p_iU_i\rho U_i^\dagger`$. The specified **purification** is an extra resource: the completely positive map by itself does not promise that its environment is available coherently. If a minimal dilation is realized in a unitarily rotated environment basis, a helper with full known coherent access can absorb that rotation into the POVM. An inaccessible part of the purification, or an already dephased record, changes the task.

## Reporting architecture

- The helper chooses any POVM $`\{E_y\}_{y\in\mathcal Y}`$ on the accessible environment, with $`E_y\succeq0`$ and $`\sum_yE_y=I_E`$. Local ancillary systems, internal measurements, and private randomness are allowed. Any local operation whose only external output is the classical input symbol can be represented by such a POVM, with internal records summed out. We do not bound its gate complexity or locality.
- The report is a single use of the supplied finite classical channel $`W(z|y)`$, with input alphabet $`\mathcal Y`$ and output alphabet $`\mathcal Z`$. The receiver observes $`z`$, not necessarily $`y`$. Each conditional probability column obeys $`\sum_zW(z|y)=1`$. Erasures and asymmetric errors are allowed. The channel is independent of the data and helper except through its input symbol.
- Given $`z`$, the receiver may apply any trace-preserving completely positive map $`\mathcal R_z`$ to the data. Receiver-side local ancillas and private randomness are included in these maps. The final output dimension equals $`d`$.
- The helper cannot access data or reference directly, the receiver cannot access the true report, and no extra quantum channel, preshared helper–receiver entanglement, input bypass, input encoding, extra report, receiver-to-helper feedback, or joint operation across the cut is supplied. Shared classical randomness, if used, only mixes deterministic choices with the same resources and cannot beat the bounds below. In the teleportation representation discussed in [the uniform theorem](uniform-coding.md#examples), the maximally entangled pair is already built into the supplied isometry, rather than an additional resource for this reporting step.

The post-report conditional data maps and the all-trials corrected map are

```math
\begin{aligned}
\mathcal N_z(\rho)
&=\sum_{i,j=1}^r\sqrt{p_ip_j}\,
     \langle j|F_z|i\rangle U_i\rho U_j^\dagger,
&F_z&=\sum_y W(z|y)E_y,\\
\mathcal C&=\sum_z\mathcal R_z\circ\mathcal N_z.&
\end{aligned}
```

Each $`\mathcal N_z`$ is trace-nonincreasing and completely positive. The $`F_z`$ form a POVM; consequently $`\mathcal C`$ is CPTP. This equation includes *all* possible outcomes and is unconditional. There is no filtering or success-conditioned fidelity. In particular, the results do not depend on discarding bad records or reporting a herald.

A fixed-length memoryless block of $`m`$ report uses is included by taking $`W^{\otimes m}`$ as the single aggregate channel. The helper may jointly measure all accessible environments, choose its input word, and the receiver may jointly process all data after the aggregate output word. If there are $`n`$ independent physical noise uses, the dilation is $`V^{\otimes n}`$ with data dimension $`d^n`$ and error index space of size $`r^n`$. All $`n`$ noise uses and $`m`$ report uses are charged, including unsuccessful correction branches. The model is noninteractive: no adaptive backchannel between block report transmissions is supplied. The receiver retains the data noiselessly until correction in this ideal model; waiting-time errors, decoding delay and apparatus gate costs require a separate implementation budget.

## Two exact objectives

Let $`|\Phi_d\rangle=d^{-1/2}\sum_{a=1}^d |a\rangle_R|a\rangle_D`$ denote a **normalized** maximally entangled state, and $`\Phi_d=|\Phi_d\rangle\langle\Phi_d|`$. Define the normalized Choi state $`J(\mathcal C)=(\operatorname{id}_R\otimes\mathcal C)(\Phi_d)`$.

1. The all-trials entanglement fidelity relative to identity is

```math
F_e(\mathcal C)=\langle\Phi_d|J(\mathcal C)|\Phi_d\rangle.
```

This is overlap with a pure state (no square root). It lies in $`[0,1]`$. Larger is better. It is not the Haar average state fidelity, although the two are affinely related for channels on a fixed dimension.

2. The reference-inclusive worst-case restoration error is

```math
\delta_\diamond(\mathcal C)
=\tfrac12\|\mathcal C-\operatorname{id}_D\|_\diamond.
```

The diamond norm is the completely bounded trace norm; for two channels it suffices to test states including a reference of dimension $`d`$. Smaller is better. The optimized objectives are $`F^\star_e=\max_{\{E_y\},\{\mathcal R_z\}}F_e(\mathcal C)`$ and $`\delta_\diamond^\star=\min_{\{E_y\},\{\mathcal R_z\}}\delta_\diamond(\mathcal C)`$. Finite-dimensional compactness ensures the optima are attained.

For every admissible channel, not just in the main theorem,

```math
\delta_\diamond(\mathcal C)\geq\tfrac12\|J(\mathcal C)-\Phi_d\|_1
\geq 1-F_e(\mathcal C).
```

The first comparison evaluates the diamond norm on one particular entangled input; the second uses the two-outcome test with effect $`\Phi_d`$. The inequality is not an equality for general channels. The exact results identify strategies saturating it: in the uniform theorem a corrected mixture of unitaries has traceless wrong corrections; in the biased qubit theorem the corrected channel becomes dephasing. Thus they optimize both objectives simultaneously and not merely on a favorable input.

## The classical error-label baseline

The helper measures $`E`$ in its designated orthogonal error basis, obtaining $`i`$ with input-independent probability $`p_i`$. It then encodes $`i`$ as a report input $`y_i`$. Repeated codewords, including deliberately mapping every label to one report, are allowed. The receiver decodes the most likely label $`j(z)`$ from $`z`$ and applies $`U_{j(z)}^\dagger`$.

With arbitrary priors, the optimum label-first classical success probability is

```math
P_{\mathrm{cl}}(p,W)=\max_{(y_1,\ldots,y_r)\in\mathcal Y^r}
\sum_z\max_i p_iW(z|y_i).
```

Deterministic encoders suffice: the Bayes success is convex in the stochastic encoder and is maximized at an extreme point. For Hilbert–Schmidt-orthogonal unitaries no arbitrary CPTP receiver can improve this label-first score: the conditional unnormalized Choi state is diagonal in the orthonormal error Choi basis with eigenvalues $`p_i W(z|y_i)`$, while the receiver score effect is positive of trace one. A maximum eigenvalue is attainable by the inverse unitary for the maximum-posterior label. Every wrong correction is traceless, so this strategy also has exact half-diamond error $`1-P_{\mathrm{cl}}(p,W)`$. This is a comparison against the entire label-first class under the same report, not just against an uncoded or hardwired identity decoder.

The two principal questions are whether a more general coherent environment measurement beats this class, and, if so, by how much. The [uniform theorem](uniform-coding.md) proves equality for arbitrary finite report channels. [Biased dephasing](biased-feedback.md) identifies a strict separation in a simple nonuniform model. Neither is a statement about noise channels without accessible purification, nor a universal protocol for arbitrary nonorthogonal errors.
