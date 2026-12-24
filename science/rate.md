# Finite-block bounds and the asymptotic report rate

The [uniform coding theorem](uniform-coding.md) and the [biased binary counterexample](biased-feedback.md) characterize two extremes. For an arbitrary nonuniform orthogonal-error prior, the finite-block optimum need not be classical. Nevertheless, a spectrum-based converse gives an explicit bound at every block length and establishes a sharp asymptotic communication threshold, including a strong converse for arbitrary collective environment measurements.

## General finite-block bounds

Let $`\pi=(\pi_1,\ldots,\pi_r)`$ be the error probabilities, ordered nonincreasingly and with zero-probability terms omitted. The unitaries are known and Hilbert–Schmidt orthogonal. The physical isometry is

```math
V=\sum_{i=1}^r\sqrt{\pi_i}\,U_i\otimes |i\rangle,
\qquad \pi_{r+1}=0.
```

Write $`P_{\rm cl}(k,W)`$ for the largest average correct-decoding probability for $`k`$ equiprobable messages sent through the given finite classical reporting channel $`W`$. Encoders can choose any of its inputs (repeated inputs are permitted), and decoders use every output. In particular $`P_{\rm cl}(1,W)=1`$. Write $`P_{\rm cl}(\pi,W)`$ for the analogous optimal probability with the nonuniform message prior $`\pi`$:

```math
P_{\rm cl}(\pi,W)=
\max_{y_1,\ldots,y_r}\sum_z \max_i \pi_i W(z\mid y_i).
```

For any single aggregate reporting channel $`W`$ (including a fixed finite-length product channel as one aggregate use), define

```math
\alpha_k=k(\pi_k-\pi_{k+1}),
\qquad \sum_{k=1}^r \alpha_k=1.
```

**Finite-block theorem.** The optimal entanglement fidelity of recovery, and the minimum half-diamond error from the identity, obey

```math
\boxed{
P_{\rm cl}(\pi,W)\le F_e^\star\le
\sum_{k=1}^r\alpha_k P_{\rm cl}(k,W),
}
```

```math
\boxed{
1-\sum_{k=1}^r\alpha_k P_{\rm cl}(k,W)
\le \delta^\star\le 1-P_{\rm cl}(\pi,W).
}
```

All bounds permit unrestricted joint measurements on the available bath and arbitrary deterministic receiver channels. No extra information is sent when using the upper bounds. The terms in the converse are classical optimizations over the actual reporting channel, not an information budget deduced by assuming error-label measurement.

For a uniform prior, only $`\alpha_r=1`$ is nonzero and the bounds reduce to the exact [uniform theorem](uniform-coding.md). For a deterministic prior, the known inverse unitary recovers exactly without a report. For a biased prior the finite-block bounds need not coincide. In particular, the asymmetric binary solution explicitly gives examples in this gap.

### Proof

Measuring the environmental label in its canonical basis, encoding the result, taking the maximum-posterior decision, and applying the inverse guessed unitary gives $`P_{\rm cl}(\pi,W)`$. The corrected identity branch has probability $`P_{\rm cl}(\pi,W)`$, while incorrect corrected unitaries are traceless by Hilbert–Schmidt orthogonality. Their Choi vectors are orthogonal to the identity Choi vector. Convexity and that orthogonality show that this channel simultaneously has entanglement fidelity $`P_{\rm cl}(\pi,W)`$ and half-diamond error $`1-P_{\rm cl}(\pi,W)`$.

For the converse let $`D=\mathrm{diag}(\pi)`$ and let the bath's true POVM have effects $`E_y`$. The effect associated with a reported output $`z`$ is

```math
B_z=\sum_y W(z\mid y)E_y .
```

As in the uniform theorem, the normalized Choi states of the $`U_i`$ define an isometry $`J`$. The subnormalized Choi state for output $`z`$ is $`J\sqrt D B_z^{\mathsf T}\sqrt D J^\dagger`$. The trace-one recovery score yields the upper bound

```math
F_e\le\sum_z\lambda_{\max}(\sqrt D B_z^{\mathsf T}\sqrt D)
=\sum_z\lambda_{\max}(\sqrt B_z D\sqrt B_z).
```

The eigenvalue equality follows by transposition (since $`D`$ is real diagonal) and equality of the nonzero eigenvalues of $`X^\dagger X`$ and $`XX^\dagger`$ for $`X=\sqrt B_z\sqrt D`$.

Let $`\Pi_k`$ project onto the first $`k`$ sorted error coordinates. The layer-cake decomposition of the prior is

```math
D=\sum_{k=1}^r(\pi_k-\pi_{k+1})\Pi_k.
```

Use subadditivity of $`\lambda_{\max}`$ for positive matrices and switch the order of the products again. This gives

```math
F_e\le\sum_{k=1}^r(\pi_k-\pi_{k+1})
\sum_z\lambda_{\max}(\Pi_kB_z\Pi_k).
```

For each $`k`$, projecting all the bath POVM effects onto $`\Pi_k`$ gives a valid POVM on a $`k`$-dimensional space. The uniform proof's matrix bound applies to **every** such POVM:

```math
\sum_z\lambda_{\max}(\Pi_k B_z\Pi_k)
\le k P_{\rm cl}(k,W).
```

Thus the stated upper bound follows. No assumption that the optimum arbitrary detector is diagonal in the error-label basis is used. No additional shared randomness, revelation of a type label, or communication of any ensemble decomposition is required: the layer decomposition appears only in the bound, not in a physical protocol. The half-diamond converse is the Choi test inequality $`\delta\ge1-F_e`$.

## IID errors and a memoryless noisy report

Now let the supplied error prior $`\pi`$ be independently used on $`n`$ systems, with joint noise isometry $`V^{\otimes n}`$. The receiver must restore the **entire** $`d^n`$-dimensional data input, including any entanglement with a reference. The helper may keep and jointly measure all $`n`$ environments. The only report resource is $`m=m_n`$ uses of a fixed finite, memoryless classical channel $`W`$ without feedback from the receiver. Equivalently, the helper's POVM outcome selects an input word of $`W^{\otimes m}`$ and the receiver gets its complete output word. This can include correlated input symbols and randomized encoding; it does not include new environment measurements chosen using backward channel reports. The receiver may employ an arbitrary joint recovery.

Let $`H(\pi)`$ be Shannon entropy in bits and $`C(W)`$ the ordinary classical capacity in bits per report use. Assume $`H(\pi)\gt 0`$ and $`C(W)\gt 0`$.

**First-order threshold and strong converse.** Let the number of reporting uses per physical noise use be $`\gamma=m_n/n`$. Then:

- If $`\liminf_{n\to\infty}\gamma\gt H(\pi)/C(W)`$, there are strategies with reference-inclusive half-diamond error tending to zero.
- If $`\limsup_{n\to\infty}\gamma\lt H(\pi)/C(W)`$, the optimal entanglement fidelity tends to zero exponentially in the noise-block length and the optimal half-diamond error tends to one, even for arbitrary collective measurements and receiver recoveries.

The threshold is therefore exact in first-order rate, not merely a necessary entropy inequality. Neither convergence claim includes equality at the threshold; second-order and finite-block behavior in that regime are distinct questions.

### Achievability: ordinary source and channel coding

Choose a positive typical-set margin small enough that the number of typical error words is bounded by $`2^{n[H(\pi)+\eta]}`$ and their rate through the reporting channel is strictly below $`C(W)`$. The product labels are sampled according to $`\pi^{\otimes n}`$, independently of the data state. Measure all labels, and compress these classical words by indexing the typical set. The atypical probability tends to zero.

An ordinary classical channel code (with maximal message error tending to zero, obtained by expurgation if needed with negligible rate penalty) transmits the index within the supplied $`m`$ uses. Decode and apply the inverse tensor-product error. The probability of incorrect correction is at most the atypical probability plus the coding error, so tends to zero. The same Pauli-orthogonality argument applies to tensor-products of arbitrary Hilbert–Schmidt orthogonal unitaries: whenever two error words differ, their corrected unitary has trace zero. Thus this probability is exactly the recovered channel's entanglement infidelity and half-diamond error.

This counts the entire report word and all noise uses. Arbitrary classical processing and calibrated quantum label measurements/corrections are permitted in the model; no efficiency claim for finding or implementing a capacity-achieving code is implicit.

### Strong converse: collective detectors do not defeat the rate threshold

Apply the finite-block theorem to the sorted $`r^n`$ product prior $`\pi^{\otimes n}`$ and the aggregate classical channel $`W^{\otimes m}`$. Let $`p_i^{(n)}`$ be the sorted product probabilities and construct $`\alpha_k^{(n)}`$ as before. Then

```math
F_e^\star(n,m)\le\sum_{k=1}^{r^n}
\alpha_k^{(n)}P_{\rm cl}(k,W^{\otimes m}).
```

Choose $`\eta\gt 0`$ small enough that for all sufficiently large $`n`$,

```math
mC(W)\le n[H(\pi)-3\eta].
```

Set $`K_n=\lfloor 2^{n[H(\pi)-\eta]}\rfloor`$, and assume $`n`$ large enough that $`K_n\ge1`$. The weight below that index is bounded by the mass of the $`K_n`$ most probable error words, because telescoping gives

```math
\sum_{k=1}^{K_n} k(p_k^{(n)}-p_{k+1}^{(n)})
=\sum_{k=1}^{K_n}p_k^{(n)}-K_n p_{K_n+1}^{(n)}
\le\sum_{k=1}^{K_n}p_k^{(n)}.
```

By the asymptotic equipartition property, except for probability tending to zero, a word has probability at most $`2^{-n[H(\pi)-\eta/2]}`$. The total probability of any $`K_n`$ such words is at most $`2^{-n\eta/2}`$. Hence the total weight on $`k\le K_n`$ in the bound tends to zero. In fact this term is exponentially small: the source information density is a sum of IID bounded random variables $`-\log_2\pi_i`$ on the positive support. Let $`B_\pi`$ be their maximum minus minimum. The exceptional lower tail is bounded, by Hoeffding's inequality, by

```math
\exp\!\left(-\frac{n\eta^2}{2B_\pi^2}\right)
```

if $`B_\pi\gt 0`$, and is zero if the surprisal is constant (e.g. the uniform prior). Adding $`2^{-n\eta/2}`$ bounds the entire low-index layer weight.

For every larger $`k`$, we have $`\log_2 k\gt n[H(\pi)-\eta]`$ and consequently a uniform margin above the $`m`$-use channel's ordinary classical coding threshold. The classical strong converse, in its uniform-away-from-capacity form, gives

```math
\sup_{k>K_n} P_{\rm cl}(k,W^{\otimes m})\longrightarrow0.
```

This is inherited classical channel coding; see, for example, [Verdú–Han (1994)](https://web.mit.edu/6.441/www/reading/IT-V40-N4.pdf) for the information-density converse framework. Alternatively, a direct elementary classical bound suffices here. Select a capacity-achieving output distribution $`Q`$ for the finite channel (an output letter unreachable from every input may be omitted). The capacity information-radius identity gives

```math
D(W(\cdot\mid y)\|Q)\le C(W)\quad\text{for every input }y.
```

For any fixed codeword $`y^m`$, under the resulting classical output $`Z^m`$, the log-likelihood ratio against $`Q^{\otimes m}`$ is a sum of independent terms with total mean at most $`mC(W)`$ and each term contained in a finite interval of length at most $`B_W`$, depending only on $`W,Q`$. The log terms on their possible outputs are bounded; zero-probability outputs do not enter the range. Let $`D_i`$ be the disjoint decoding regions of a deterministic code. For any $`s\gt 0`$, splitting the likelihood ratio at $`\log_2 k-s`$ gives its average success bound

```math
P_{\rm succ}\le
\sup_{y^m}\Pr_{W^{\otimes m}(\cdot\mid y^m)}
\!\left[\log_2\frac{W^{\otimes m}(Z^m\mid y^m)}{Q^{\otimes m}(Z^m)}
\ge\log_2 k-s\right]+2^{-s}.
```

Choose $`s=n\eta`$. For $`k\gt K_n`$ the threshold exceeds $`mC(W)`$ by at least $`n\eta`$. Hoeffding bounds the first term by

```math
\exp\!\left(-\frac{2n^2\eta^2}{mB_W^2}\right)
```

for $`m\gt 0, B_W\gt 0`$. It decays exponentially in $`n`$, since $`m=O(n)`$ in this converse. If $`B_W=0`$, the likelihood ratio is deterministic and the upper-tail term vanishes. The case $`m=0`$ has success $`1/k`$ and does not require the ratio. The second term $`2^{-n\eta}`$ is also exponentially small. Randomized classical encoders and decoders cannot improve the optimum against deterministic ones, since the objective is linear in each choice separately.

The two groups of layers, $`k\le K_n`$ and $`k\gt K_n`$, therefore both contribute vanishing fidelity. It follows that $`F_e^\star\le e^{-\Omega(n)}`$ for rates separated below the threshold by a fixed positive gap (the estimate does not purport to give the optimal exponent); testing the restored normalized Choi state against the identity then gives $`\delta^\star\to1`$. This bound covers all collective detector measurements, even if their chosen ensembles across uses are not canonical error labels, without requiring a detector to reveal the error word.

### Degenerate cases

If $`H(\pi)=0`$, the supplied error is a single known unitary, so no report is needed. If $`C(W)=0`$ and $`H(\pi)\gt 0`$, the reporting channel's rows coincide and no number of reports changes the data receiver's information. The best possible fidelity for an $`n`$-use block is $`\max_i(\pi_i)^n`$ by the finite-block theorem with $`P_{\rm cl}(k,W^{\otimes m})=1/k`$ (the telescoping weighted sum equals the largest probability). The matching strategy always inverts the most likely unitary; the fidelity thus decays to zero and the half-diamond error tends to one. If both are zero, use the deterministic-error case.

## Limits and interpretation

The threshold uses the known IID orthogonal-error law, a supplied full purified environment, an ordinary memoryless report channel, and the exact restoration task on the full data dimension. In particular, quantum error-correcting encodings that protect a smaller input subspace or retain a noiseless quantum bypass are not included. No additional entanglement between the helper and data receiver is supplied. Incomplete environment access, uncalibrated basis rotations, nonorthogonal errors and feedback-adaptive report inputs all define different problems.

The strict finite-block coherent advantage for biased errors is consistent with the first-order classical threshold: a better use of a limited noisy report can lower finite-shot restoration error without lowering the asymptotically necessary number of report uses per IID error. The [comparison at the same budget](coherent-advantage.md#the-same-number-of-report-uses) shows that the additive gain vanishes even at the threshold for fixed links with positive capacity and positive minimum dispersion.
