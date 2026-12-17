# Exact coding law for uniform orthogonal errors

[Scientific account](README.md) · [Model](model.md) · [Biased dephasing](biased-feedback.md) · [Asymptotic rates](rate.md)

## The theorem

Take any finite-dimensional family of $`r`$ Hilbert–Schmidt-orthogonal unitaries, with uniform weights $`1/r`$, and the full purified environment in the [model](model.md). Take any finite reporting channel $`W(z|y)`$. Write

```math
P_{\mathrm{cl}}(r,W)=\frac1r\max_{(y_1,\ldots,y_r)\in\mathcal Y^r}
\sum_z\max_{1\leq i\leq r}W(z|y_i).
```

This is the ordinary optimal average decoding success for $`r`$ equiprobable classical messages through one use of $`W`$. Codewords may coincide; the formula allows fewer effective input symbols than messages. Then:

```math
\boxed{F_e^\star=P_{\mathrm{cl}}(r,W),\qquad
\delta_\diamond^\star=1-P_{\mathrm{cl}}(r,W).}
```

An optimal procedure is simple in this resource model: measure the error label, encode it by a maximizing classical code, decode a maximum-likelihood label and invert the decoded unitary. This works for every unknown input, including any reference correlations. It uses exactly one aggregate report-channel use, and it does not require a general joint coherent environment measurement.

The equality concerns the optimum under the stated access model, not every scheme. The classical coding optimum may itself be computationally hard; the theorem is not an efficient general code-design algorithm or a hardware-depth estimate. In particular, if the aggregate report is a memoryless block channel, ordinary finite-block classical coding results can be used directly under their own assumptions.

## Proof, part 1: reduce arbitrary quantum strategies to an eigenvalue payoff

Set $`|u_i\rangle=(I_R\otimes U_i)|\Phi_d\rangle`$. Orthogonality implies

```math
\langle u_i|u_j\rangle=\frac1d\operatorname{Tr}(U_i^\dagger U_j)=\delta_{ij}.
```

Thus $`L:|i\rangle\mapsto |u_i\rangle`$ is an isometric embedding of $`\mathbb C^r`$ into the Choi space. The purified Choi vector before detection is $`r^{-1/2}\sum_i|u_i\rangle|i\rangle_E`$. After the receiver obtains $`z`$, the subnormalized Choi state (before recovery) is

```math
\sigma_z=\frac1r\sum_{i,j}\langle j|F_z|i\rangle|u_i\rangle\langle u_j|
=\frac1r L F_z^{\mathsf T}L^\dagger,
\quad F_z=\sum_yW(z|y)E_y.
```

The transpose is in the fixed error basis, and it preserves eigenvalues. For any conditional CPTP receiver map $`\mathcal R_z`$, define

```math
H_z=(\operatorname{id}_R\otimes\mathcal R_z^\dagger)(\Phi_d).
```

Its adjoint is completely positive, so $`H_z\succeq0`$. The normalized Choi convention gives

```math
\operatorname{Tr}H_z
=\operatorname{Tr}\!\left[\Phi_d(I_R\otimes\mathcal R_z(I_D))\right]
=\frac{\operatorname{Tr}\mathcal R_z(I_D)}{d}=1.
```

The last step uses trace preservation, **not unitality**. This is why the bound applies to general recovery channels, rather than assuming a unitary recovery. It follows that

```math
F_e(\mathcal C)=\sum_z\operatorname{Tr}(H_z\sigma_z)
\leq\sum_z\lambda_{\max}(\sigma_z)
=\frac1r\sum_z\lambda_{\max}(F_z).\tag{1}
```

The remaining problem is to bound the sum of maximum eigenvalues for one POVM and many post-report linear combinations of its effects. Bounding each term separately by $`\max_y W(z|y)`$ would neglect that the same detector must work for every $`z`$ and would not recover the limit of just $`r`$ classical codewords.

## Proof, part 2: one random frame rounds all receiver outcomes

The following self-contained argument gives the required payoff inequality. It specializes the established signaling-dimension mathematics of Frenkel–Weiner; we do **not** claim a new general classical-simulation theorem. The connection to noisy-report full-channel recovery, including both optimized objectives and their biased exceptions, is the purpose of this account.

Refine each positive effect into rank-one terms,

```math
E_y=\sum_{\ell:\,b(\ell)=y}v_\ell v_\ell^\dagger,
\qquad A=(v_1\ \cdots\ v_s),\qquad AA^\dagger=I_r.
```

An empty set of terms is permitted for a zero effect. The columns form a Parseval frame. For an $`r`$-element subset $`S`$ of the column indices, choose $`S`$ with probability

```math
\Pr(S)=|\det A_S|^2.
```

Cauchy–Binet gives $`\sum_{|S|=r}\Pr(S)=\det(AA^\dagger)=1`$. This is a fixed-size determinant (volume) sampling distribution. It samples $`r`$ column *indices*; their coarse labels $`b(\ell)`$ need not be distinct.

For any index set $`T`$, define $`E_T=\sum_{\ell\in T}v_\ell v_\ell^\dagger`$. The same Cauchy–Binet identity restricted to its complement gives

```math
\Pr(S\cap T=\varnothing)=\det(I_r-E_T)
\leq1-\lambda_{\max}(E_T).
```

Indeed $`0\preceq E_T\preceq I_r`$, so the determinant is the product of numbers $`1-\lambda_j(E_T)`$ in $`[0,1]`$ and is at most the smallest factor. Equivalently $`\Pr(S\cap T\neq\varnothing)\geq\lambda_{\max}(E_T)`$.

Fix a receiver outcome $`z`$ and let $`T_z(t)=\{\ell:W(z|b(\ell))\geq t\}`$ for $`0\lt t\leq1`$. The layer-cake identity gives

```math
\begin{aligned}
\mathbb E_S\max_{\ell\in S}W(z|b(\ell))
&=\int_0^1\Pr(S\cap T_z(t)\neq\varnothing)\,dt\\
&\geq\int_0^1\lambda_{\max}(E_{T_z(t)})\,dt\\
&\geq\lambda_{\max}\left(\int_0^1 E_{T_z(t)}\,dt\right)
=\lambda_{\max}(F_z).
\end{aligned}
```

The penultimate step uses convexity of maximum eigenvalue. The integral reduces to a finite sum across the finitely many likelihood thresholds. Crucially, the distribution over frames is independent of $`z`$. Summing these inequalities therefore produces **one** sampled frame whose total score is at least the quantum eigenvalue sum:

```math
\sum_z\lambda_{\max}(F_z)
\leq\mathbb E_S\sum_z\max_{\ell\in S}W(z|b(\ell))
\leq\max_{(y_1,\ldots,y_r)}\sum_z\max_i W(z|y_i).\tag{2}
```

Each sampled frame supplies an admissible multiset of $`r`$ classical codewords. Combining (1) and (2) proves the universal converse. Although determinant sampling appears in the proof, an actual correction protocol need not generate or store samples: the statement guarantees that some classical code has score at least as large as any given POVM.

### Alternative derivation from the signaling-dimension theorem

For each $`z`$ pick an eigenstate $`\rho_z`$ of $`F_z`$ with maximum eigenvalue. The column-stochastic matrix $`B(y|z)=\operatorname{Tr}(\rho_zE_y)`$ is obtainable by measuring $`r`$-dimensional states with a fixed POVM. Frenkel and Weiner, [Classical information storage in an n-level quantum system](https://arxiv.org/abs/1304.5723), Theorem 3, show that the convex hull of such matrices equals the classical convex hull of deterministic column-stochastic matrices having at most $`r`$ nonzero rows. Hence for the linear objective

```math
\sum_{z,y}W(z|y)B(y|z)=\sum_z\lambda_{\max}(F_z),
```

some deterministic matrix in that classical hull does at least as well. It chooses for each $`z`$ one of at most $`r`$ row labels, so its total is no larger than the right side of (2). This is the same payoff bound using an established, more general theorem, with neither a novel rank claim nor an independent communication advantage attributed to the mathematical rounding step.

## Proof, part 3: attaining two objectives with the same code

Pick a maximizing multiset $`(y_i)_{i=1}^r`$; resolve maximum-likelihood ties arbitrarily. The helper's canonical-basis measurement supplies $`i`$ with prior $`1/r`$. It reports $`y_i`$ and the receiver applies $`U_{j(z)}^\dagger`$ after decoding. The corrected channel is the random-unitary channel

```math
\mathcal C(\rho)=\frac1r\sum_{i,z}W(z|y_i)
U_{j(z)}^\dagger U_i\,\rho\, U_i^\dagger U_{j(z)} .
```

On a correctly decoded record the correction equals identity, and on an incorrect record the normalized Choi overlap with identity vanishes because

```math
\frac1{d^2}|\operatorname{Tr}(U_{j(z)}^\dagger U_i)|^2
=\begin{cases}1,&j(z)=i,\\0,&j(z)\ne i.\end{cases}
```

Thus $`F_e(\mathcal C)=P_{\mathrm{cl}}(r,W)`$, attaining the converse. Put $`P=P_{\mathrm{cl}}(r,W)`$. For $`P\lt 1`$, write the same corrected channel as $`P\operatorname{id}+(1-P)\mathcal M`$ where $`\mathcal M`$ is the normalized mixture of wrong-correction channels. The distance between channels is at most two in diamond norm, so $`\delta_\diamond(\mathcal C)\leq 1-P`$. At $`P=1`$, the channel is exactly identity.

Conversely, every protocol has half-diamond error at least $`1-F_e(\mathcal C)`$ by the [Choi test](model.md#two-exact-objectives), and the fidelity converse imposes $`1-F_e(\mathcal C)\geq1-P`$. The maximizing classical code attains the lower bound with equality. This completes both halves of the theorem. Orthogonality of the unknown-input error *unitaries* is the key reason why the channel-level error equals the decoder failure probability; no assumption of distinguishable actual data outputs is needed.

## Examples

### Uniform dephasing and noiseless finite messages

For the uniform qudit phase errors $`Z^i`$, $`i=0,\ldots,d-1`$, with $`Z|a\rangle=e^{2\pi ia/d}|a\rangle`$, the reduced channel completely erases coherence in the computational basis. Its purification can be realized by coherently copying the basis index into a $`d`$-dimensional environment and rotating that register's Fourier basis. Access to the environment in this example is essential; simply sending the already dephased data would not permit the restoration.

If $`W`$ is a noiseless classical message with $`M`$ distinguishable symbols, then $`P_{\mathrm{cl}}=\min(1,M/r)`$: at most one message can be decoded correctly per occupied symbol; using $`\min(r,M)`$ occupied symbols attains it. For $`n`$ uniformly phase-flipped qubits, $`r=2^n`$. A noiseless $`m`$-bit report therefore yields precisely

```math
F_e^\star=\min(1,2^{m-n}),\qquad
\delta_\diamond^\star=1-\min(1,2^{m-n}).
```

This counts every branch and uses the full unknown $`n`$-qubit state as the input, not an encoded subspace.

### Two uniform phase errors through a noisy report

For one uniformly phase-flipped qubit and a binary symmetric channel of crossover $`\epsilon\in[0,1/2]`$, distinct report codewords give $`F_e^\star=1-\epsilon`$ and $`\delta_\diamond^\star=\epsilon`$. With $`m\geq1`$ independent BSC uses, send the label as $`0^m`$ or $`1^m`$. These two words differ in all positions, so maximum-likelihood decoding is majority voting (ties contribute chance $`1/2`$). This is optimal: any two length-$`m`$ words differ in a subset of positions; the other positions provide no label information, and appending differing positions cannot hurt optimal decoding. The exact block error is

```math
\delta_\diamond^\star
=\Pr(K>m/2)+\tfrac12\Pr(K=m/2),\qquad K\sim\operatorname{Binomial}(m,\epsilon).
```

For $`m=3`$ it is $`3\epsilon^2-2\epsilon^3`$. No coherent environment readout can improve this error when supplied precisely the same three report uses. This example contrasts with the [biased case](biased-feedback.md), where choosing a coherent detector basis helps even with one noisy bit.

### Uniform iid error blocks

For $`n`$ independent copies of the uniform orthogonal ensemble, the $`r^n`$ tensor-product unitaries remain Hilbert–Schmidt-orthogonal. Combining them with $`m`$ independent uses of a finite reporting channel gives the exact finite-length statement

```math
\delta_{\diamond,n,m}^\star=1-P_{\mathrm{cl}}(r^n,W^{\otimes m}).
```

A collective POVM on every environment and arbitrary global recovery is already allowed. Therefore genuine finite-block classical coding bounds transfer without a quantum overhead, under the same fixed-length nonadaptive report architecture. First-order extensions and limitations for biased ensembles are separate in [the rate account](rate.md).

### Teleportation as a particular dilation

A complete uniform Weyl ensemble on a $`d`$-level target has $`r=d^2`$. It realizes the completely depolarizing channel when no report is delivered. A standard teleportation resource supplies this dilation: the helper receives the unknown input and the helper half of one maximally entangled pair, while the receiver holds the other half. Expressing the helper's two registers in the generalized Bell basis yields the coherent expansion $`d^{-1}\sum_i |i\rangle_E U_i|\psi\rangle_D`$ up to basis and phase conventions. The helper can therefore make any measurement on those two registers in this representation, not just the Bell measurement, and the receiver can apply arbitrary conditional CPTP recovery. If the only communication is the prescribed finite classical report $`W`$, the theorem gives $`F_e^\star=P_{\mathrm{cl}}(d^2,W)`$ and the exact half-diamond error. For qubit teleportation through one noiseless bit this is $`F_e^\star=1/2`$, with $`\delta_\diamond^\star=1/2`$; two noiseless bits give identity. The supplied maximally entangled pair is indispensable in this mapping and is charged as the resource producing the dilation. The result is not a comparison with arbitrary additional entanglement, interactive communication or teleportation schemes that alter the resource.

## Scope and attribution

The resource reduction uses known classical-simulation/signaling-dimension mathematics and established random-unitary environment correction. The operational result is the exact coding equality for both noisy-report full-channel objectives, allowing arbitrary helper POVMs and arbitrary conditional receiver CPTP maps. Uniformity ensures the effective subnormalized Choi states in (1) have the factor $`1/r`$. A biased prior inserts a nontrivial diagonal weighting that can make a coherent mixture of two orthogonal errors optimally invertible even when the label cannot be faithfully transmitted. Thus the uniform theorem is not a theorem on arbitrary random-unitary mixtures; the [biased analysis](biased-feedback.md) gives an explicit boundary. See [related work](../references/RELATED_WORK.md) for sources and comparison of access models.
