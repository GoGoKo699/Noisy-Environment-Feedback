# How much can a coherent detector gain?

Suppose the best classical report on the error label fails once in a hundred attempts. A coherent detector can sometimes reduce that to roughly four failures in ten thousand. Could it reach one in a million?

**No.** Even an arbitrary collective detector must have entanglement infidelity at least one in twenty thousand in this example. Across channels the improvement in small errors is at most quadratic. At a fixed noisy link used many times there is a different conclusion. Under the positive-dispersion conditions below, the additive advantage vanishes uniformly over the error laws, including ones that change with the block length.

## One classical number bounds both scores

Use the [full-environment model](model.md). The helper has the complete purification of known Hilbert–Schmidt orthogonal random-unitary noise. It can make any joint measurement. The receiver gets the noisy data and the output of a finite classical report channel $`W`$, which can represent a whole block. Recovery is trace preserving on the full data space. All trials count, with the input reference untouched.

Sort the error probabilities $`\pi_1\ge\cdots\ge\pi_r\gt0`$. Let $`p=P_{\mathrm{cl}}(\pi,W)`$ be optimal error-label decoding success through this channel. Write $`s(k)=P_{\mathrm{cl}}(k,W)`$ for optimal success with $`k`$ equiprobable messages, allowing repeated codewords. Let $`f=F_e^\star`$ be optimal entanglement fidelity on a maximally mixed input and $`g=1-\delta^\star`$ be one minus minimum half-diamond error. The two optimizations may use different detectors.

**Theorem.** For every such ensemble and finite channel,

```math
p\le g\le f\le R(\pi,W)
:=\sum_{i=1}^r\pi_i s(i)
\le p(1-\ln p).
```

Here $`\ln`$ denotes the natural logarithm. The errors can be correlated.

**Proof.** A maximum posterior decision followed by inversion attains both scores $`p`$. The Choi test gives $`g\le f`$. The [prior-layer converse](rate.md#general-finite-block-bounds) gives

```math
f\le\sum_{k=1}^r(\pi_k-\pi_{k+1})k s(k),
\qquad \pi_{r+1}=0.
```

That step uses the trace-one recovery score and the uniform coding bound on each compressed environment space. The detector never receives a layer index. Retaining the most successful messages of a uniform code shows that $`s(k)`$ decreases weakly. Thus $`k s(k)\le\sum_{i=1}^k s(i)`$. Exchange the sums to obtain $`f\le R`$.

Write $`P_i=\sum_{j=1}^i\pi_j`$ and $`P_0=0`$. Randomly permute the first $`i`$ labels onto a best uniform code of size $`i`$. Ignore the other labels when decoding. Expected success is $`P_i s(i)`$, so a fixed assignment attains at least this much. Consequently $`s(i)\le\min(1,p/P_i)`$. On the interval from $`P_{i-1}`$ to $`P_i`$ the decreasing integrand below is at least its right endpoint value. Hence

```math
R\le\sum_i\pi_i\min(1,p/P_i)
\le\int_0^1\min(1,p/u)\,du
=p+p\ln(1/p).
```

## Two consequences for rare events

**Rare success.** For either score $`a\in\{f,g\}`$,

```math
0\le\ln(a/p)\le\ln(1+\ln(1/p)).
```

On any sequence with $`p\to0`$, the ratio $`\ln a/\ln p`$ tends to one. In particular the exponential decay rate of label success, when finite and positive, transfers exactly to both optimized quantum scores.

**Rare failure.** Put $`e=1-p`$. Since $`-\ln(1-u)\ge u`$,

```math
\frac{e^2}{2}
\le\int_0^e-\ln(1-u)\,du
=1-p(1-\ln p)
\le 1-f\le 1-g\le e .
```

The power two is attainable. Take a qubit phase flip with probability $`e`$ and a binary symmetric report of crossover $`e\in(0,1/2)`$. Both distinct codewords and a constant report give optimal decoding error $`e`$, exhausting binary label encoders up to relabeling. The [coherent detector and phase alignment](biased-feedback.md#binary-symmetric-report-a-closed-formula) give

```math
1-f=1-g=\frac{1-\sqrt{1-16e^2(1-e)^2}}{2}
\sim 4e^2.
```

This example varies both the prior and the link. It establishes the optimal power across instances. The universal constant need not be sharp.

## A short report identifying which code to use

Allow a header channel $`W_0`$ independent of the payload channel $`W`$. For a positive integer $`B`$, put $`s_0(B)=P_{\mathrm{cl}}(B,W_0)`$. Then

```math
P_{\mathrm{cl}}(\pi,W_0\times W)
\ge s_0(B)\bigl(R(\pi,W)-1/B\bigr).
```

1. Group label ranks $`i`$ by $`\lceil B s(i)\rceil`$. Rounding a success probability limits the number of groups to $`B`$ regardless of the alphabet.
2. In each nonempty group let $`k`$ be its largest rank. Assign its members by a uniform random injection to a best uniform $`k`$-message code. There are at most $`k`$ members. Expected success given the correct group is at least $`s(k)\ge s(i)-1/B`$ for each label. Decode unused messages arbitrarily.
3. Send the group through an independently permuted optimal uniform $`B`$-message header code. Each label has header success $`s_0(B)`$ averaged over the permutation. Credit trials with both decisions correct and average over labels. Some fixed assignments attain at least this mean.

Both inputs are chosen before transmission. No shared randomness is needed at execution. A noiseless header of $`b`$ bits thus suffices to come within $`2^{-b}`$ of the coherent score on the original channel. This charges extra bits. Next we fit the header inside the original budget.

## The same number of report uses

Fix a finite discrete memoryless channel $`W`$ with capacity $`C\gt0`$ in bits per use. For a capacity-achieving input law, take the variance of $`\log_2(W(Z|Y)/P_Z(Z))`$ under the induced joint law on its positive support. Let $`V_{\min},V_{\max}`$ be its least and greatest values over all such laws. Assume $`V_{\min}\gt0`$. Define $`s_m(k)=P_{\mathrm{cl}}(k,W^{\otimes m})`$. With $`\Phi`$ the standard normal distribution function, put

```math
G(x)=
\begin{cases}
\Phi(-x/\sqrt{V_{\min}}),&x\le0,\\
\Phi(-x/\sqrt{V_{\max}}),&x\gt0.
\end{cases}
```

**Uniform approximation.** Let $`I`$ be the one-based rank of the actual error label with ties broken in a fixed order. Each of $`p,g,f`$ evaluated at $`m`$ uses equals

```math
\mathbb E_\pi\,G\!\left(\frac{\log_2 I-mC}{\sqrt m}\right)+o(1).
```

The additive error tends to zero uniformly over all finite orthogonal error ensembles. The data dimension, number of errors and prior may vary with $`m`$. Relative errors near zero or one can behave differently.

**Proof.** The classical fixed-error coding theorem of [Hayashi, Theorem 2](https://arxiv.org/pdf/0801.2242) gives

```math
s_m\!\left(\left\lceil2^{mC+x\sqrt m}\right\rceil\right)\to G(x).
```

Bracket the rate offset by the offsets for neighboring target errors and use monotonicity, then let those errors converge. The smaller variance applies on the reliable side. Both limits give one half at zero. Conversion to bits rescales the standard deviation by the same factor as the rate offset.

Convergence is uniform in real $`x`$. Choose a compact interval outside which the continuous decreasing limit is within a prescribed tolerance of one or zero. Use a finite grid inside it whose successive limit values differ by at most that tolerance. Monotonicity controls each gap and both tails.

Reserve $`\ell=\lceil m^{1/3}\rceil`$ uses for the header and let $`B=m`$. The index has vanishing rate, so $`s_\ell(m)\to1`$ by positive capacity. The same convergence to $`G(x)`$ holds for $`s_{m-\ell}`$ with the **original** centering $`mC+x\sqrt m`$. Its offset in the shorter block is $`(x\sqrt m+\ell C)/\sqrt{m-\ell}\to x`$ at fixed $`x`$. Apply the grid argument again and evaluate at $`x=(\log_2 k-mC)/\sqrt m`$ to get

```math
\sup_{k\ge1}|s_m(k)-s_{m-\ell}(k)|=o(1).
```

The header bound gives $`p\ge s_\ell(m)(R(\pi,W^{\otimes(m-\ell)})-1/m)`$. The uniform estimate makes this at least $`R(\pi,W^{\otimes m})-o(1)`$. The one-shot theorem squeezes both quantum scores between the classical bounds, and uniform convergence replaces $`s_m(I)`$ by the normal profile. The error terms depend only on the fixed link and block length.

## At the entropy threshold

For an iid error source on $`r`$ labels let $`H\gt0`$ and $`V_s`$ be the mean and variance of the single-label surprisal in bits. Use $`m=nH/C+b\sqrt n+o(\sqrt n)`$ reports for $`n`$ noise uses. All three success scores tend to

```math
\mathbb E\,G\!\left(\frac{Z-bC}{\sqrt{H/C}}\right),
\qquad Z\sim\mathcal N(0,V_s).
```

For a single dispersion $`V_{\min}=V_{\max}=V`$ this simplifies, by adding independent Gaussians, to

```math
\Phi\!\left(\frac{bC}{\sqrt{V_s+HV/C}}\right).
```

To see this, sort the product probabilities $`\pi_i^{(n)}`$. Rank never exceeds inverse probability. For $`u\gt0`$,

```math
\Pr\{-\log_2\pi_I^{(n)}-\log_2 I\gt u\}
\le 2^{-u}\sum_{i=1}^{r^n}\frac1i
\le 2^{-u}(1+n\ln r).
```

On the indicated event each summand in the probability is at most $`2^{-u}/i`$. Taking $`u=3\log_2(n+1)`$ shows that log rank and surprisal differ by $`o(\sqrt n)`$ in probability. The iid central limit theorem and bounded continuity of $`G`$ give the formula, including $`Z=0`$ when $`V_s=0`$.

[Classical joint source–channel coding](../references/RELATED_WORK.md#classical-coding-at-the-threshold) already has this type of switched Gaussian limit. The additional conclusion here bounds arbitrary measurements of the purification and full-channel recovery by the same profile. The approximation does not address vanishing minimum dispersion, interactive reports, nonorthogonal errors or restricted bath measurements.

[Scientific account](README.md) · [Finite checks](../verification/README.md)
