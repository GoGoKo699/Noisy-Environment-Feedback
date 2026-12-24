# From Watrous to noisy environment feedback

Imagine sending an unknown quantum state through a known random-unitary
channel. An environment helper has access to the purification of the noise;
a receiver has only the noisy quantum output and a classical report passed
through a second, noisy channel. The central question is whether reading the
environment coherently, instead of identifying the unitary error first,
can improve restoration of the entire input channel.

The selected educational anchor is **John Watrous, The Theory of Quantum
Information**, Cambridge University Press, 2018, ISBN 978-1-107-18056-7.
Section references below refer to the author's **2018 prepublication
manuscript**, whose preface is dated January 2018; the author identifies
the published book as appearing in April 2018. Use the
[author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) and its
[manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)
to locate section numbers. The manuscript is linked, not reproduced or
redistributed here.

Watrous is a suitable anchor because it develops finite-dimensional
channels, Stinespring representations, quantum measurements, trace-norm
channel distance, mixed-unitary maps, entropy, source codes, and capacities
within one common mathematical framework. It is not a textbook treatment
of this particular noisy-feedback restoration problem. This bridge
supplies the connection of that framework to conditional corrections,
the finite classical coding converse, the biased binary dephasing example,
the four-symbol mixed-bath instance, and the rate question. The [30-milestone map](MILESTONES.md) connects these
ideas; the [model](../science/model.md) owns the precise conventions and
theorem domains.

## Targeted reading from the single anchor

| Project use | Watrous manuscript sections | What to bring into this project |
|---|---|---|
| Physical registers and references, M01–M02 | [Sections 2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Density operators, tensor factors, purification and partial trace |
| Noise channel and its environment, M03–M04 | [Sections 2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf); [Section 4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Completely positive maps, isometric dilation, random-unitary noise |
| Measurements and reports, M05–M06 | [Sections 2.3.1–2.3.3 and 2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | POVM effects, classical outcomes, map representations and trace preservation |
| Choi normalization and orthogonality, M07–M08 | [Sections 1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Section 2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Vectorization, Hilbert–Schmidt inner product, channels represented as operators |
| Fidelity and distance, M09–M10 | [Sections 3.1.1, 3.2.1, 3.3.1–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | State discrimination, pure-state overlap, completely bounded trace norm |
| Finite reporting codes and spectral bounds, M11–M12 | [Sections 1.1.3, 1.2.1–1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Section 8.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf) | Positive operators, extreme points, classical probability and channel emulation |
| Information quantities and coding, M13 | [Sections 5.1.1–5.1.2, 5.2.1–5.2.3, 5.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf); [Sections 8.1.1–8.1.2, 8.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf) | Source entropy, mutual information, data processing, coding and coherent information |

The quantum-information concepts in this table are established textbook
material. The finite classical coding optimization, volume-sampling
rounding and noisy binary-feedback converse are derived or attributed in
the project proof pages. Classical source and channel coding are used in
their standard memoryless settings. The classical channel theorem is the
capacity fact needed here, not a claim about arbitrary quantum-channel
capacity. The book's Section 8.1.2 is broader than the classical special
case used by the project.

## Notation and normalization

Watrous represents vectors as columns and adjoints with a star; this
project often uses Dirac notation and a dagger. The objects agree after
fixing a tensor factor ordering.

| Watrous notation or convention | Project convention | Meaning |
|---|---|---|
| $`u,u^*,uu^*`$ | $`\lvert u\rangle,\langle u\rvert,\lvert u\rangle\langle u\rvert`$ | Vector, adjoint and pure-state projector |
| $`\mathrm{Tr}_{\mathcal Z}`$ | $`\mathrm{Tr}_{E}`$ when environment is traced out | Ordinary partial trace, without a dimension factor |
| $`\mu(y)`$ | Helper effect $`E_y`$ | Positive operator for measurement outcome $`y`$ |
| $`J(\Phi)`$ | Normalized Choi state of $`\Phi`$ | For a trace-preserving channel with input dimension $`d`$, divide Watrous's unnormalized Choi matrix by $`d`$, and reorder factors if needed |
| $`F(P,Q)`$ | Pure-target overlap in entanglement fidelity | The convention in Watrous is the root fidelity, so for a state $`\rho`$ and pure target $`\phi`$, $`F(\rho,\phi)^2=\mathrm{Tr}(\rho\phi)`$ |
| Completely bounded trace norm | Diamond norm $`\lVert\cdot\rVert_\diamond`$ | Norm of a channel difference allowing an untouched reference; project error convention includes $`1/2`$ |
| Base-two entropy | Base-two entropy and capacity | Bits per noise use and bits per report use respectively |

Subscripts distinguish the data, reference, helper's environment, and
the classical measurement and delivered-report registers. The Pauli
matrix $`Z`$ in the binary example is different from a register
carrying the delivered report (also often denoted $`Z`$).
Likewise the isometry into the normalized Choi basis is not Watrous's
Choi map $`J(\Phi)`$ itself.

## From a channel to a conditional restoration problem

For M01–M06, let the data dimension be $`d`$. A known mixed-unitary channel
with probabilities $`\pi_i`$ has the isometric extension

```math
V=\sum_i\sqrt{\pi_i}\, U_i\otimes |i\rangle_E,
\qquad
V^\dagger V=I.
```

Tracing out the bath gives $`\mathcal N(\rho)= \sum_i\pi_i U_i\rho U_i^\dagger`$. Measuring the bath in the displayed
label basis singles out one unitary branch. For another basis, the
measurement can instead select a coherent linear combination of the
unitaries. The same channel thus admits physically different conditioned
ensembles, provided the helper really has the stipulated purified
environment. This does not assume the helper can act on the data.

Suppose the helper has effects $`E_y\ge0`$ that sum to identity. A fixed
finite classical channel $`W(z\mid y)`$ corrupts the report, and the
receiver applies a CPTP map $`\mathcal R_z`$. The effective report
effects are

```math
F_z=\sum_y W(z\mid y)E_y,\qquad \sum_z F_z=I.
```

They aggregate the helper outcomes that the receiver cannot distinguish.
For example, even if the helper knows the error label perfectly, a
reporting channel with identical output distributions for every input
cannot convey that label. Keeping a hidden noiseless copy of $`y`$ at
the receiver would change the problem.

The conditioned data operation for $`z`$ may be trace decreasing; the
restored channel summed over all delivered labels is trace preserving.
The experiment includes all trials, and neither a postselected good
branch nor a data bypass proves restoration in this model. The exact
operation and restrictions appear in [Model](../science/model.md).

## The normalized Choi test and its two metrics

For M07–M10, prepare a reference maximally entangled with the data:

```math
|\Phi_d\rangle=d^{-1/2}\sum_{a=1}^d |a\rangle_R|a\rangle_D,
\qquad |u_i\rangle=(I\otimes U_i)|\Phi_d\rangle.
```

Their inner products are $`\langle u_i|u_j\rangle= \mathrm{Tr}(U_i^\dagger U_j)/d`$. Thus Hilbert–Schmidt orthogonality
of the given unitary errors is exactly orthogonality of normalized Choi
vectors. A reference register is not an extra communication resource:
it tests whether unknown, possibly entangled input data are preserved.

Entanglement fidelity of a restored channel $`\mathcal T`$ is the overlap

```math
F_e(\mathcal T)=\langle\Phi_d|(\mathrm{id}\otimes\mathcal T)
(|\Phi_d\rangle\langle\Phi_d|)|\Phi_d\rangle .
```

Testing its Choi state with the projector $`|\Phi_d\rangle\langle\Phi_d|`$
distinguishes restoration from identity with a probability gap
$`1-F_e(\mathcal T)`$. The half-diamond error is consequently at least
this gap. It is generally not equal to the gap for arbitrary channels.
Equality for the achievable channels in this project requires separate
upper bounds.

When a receiver uses inverse-label correction for an orthogonal ensemble,
every mistaken label gives a traceless unitary $`U_j^\dagger U_i`$ and
therefore zero Choi overlap. If the averaged correct-label probability is
$`s`$, the output channel is a mixture of identity with weight $`s`$
and wrong unitary channels with total weight $`1-s`$. The triangle
inequality bounds its half-diamond error by $`1-s`$; the Choi test gives
the matching lower bound. This is the reason the two optimized metrics
can coincide on these particular protocols.

## From uniform quantum recovery to a finite classical code

For M11–M12 and M14–M22, first consider sending one of $`r`$ equally
probable messages through the same finite reporting channel. A deterministic
encoder chooses one input $`y_i`$ per message. On report $`z`$, a
maximum-likelihood decoder takes an index attaining the maximum of
$`W(z\mid y_i)`$. The best success probability is

```math
P_{\mathrm{cl}}
=\frac1r\max_{y_1,\ldots,y_r}\sum_z\max_{1\le i\le r}W(z\mid y_i).
```

Repeated codewords are allowed; when the input alphabet is too small
they may be unavoidable. A randomized choice is a mixture of deterministic
choices and cannot improve the optimized success. A bath label measurement
followed by such a code attains $`P_{\mathrm{cl}}`$ as the entanglement
fidelity and $`1-P_{\mathrm{cl}}`$ as the half-diamond error.

Why cannot a coherent bath measurement do better for uniform orthogonal
errors? Let $`J|i\rangle=|u_i\rangle`$ be an isometry into the Choi
space. The subnormalized Choi branch corresponding to the delivered
report $`z`$ is

```math
\rho_z=\frac1r JF_z^T J^\dagger.
```

The transpose arises from contracting an environment effect into a
bipartite pure state in the label basis. It is a derivation step, not a
physical transpose applied to unknown data. The score operator for
a correction is

```math
H_z=(\mathrm{id}\otimes\mathcal R_z^\dagger)
(|\Phi_d\rangle\langle\Phi_d|),\qquad
H_z\ge0,\qquad\mathrm{Tr}H_z=1.
```

The trace-one identity follows because $`\mathcal R_z`$ is trace
preserving and the reduced maximally entangled state is $`I/d`$.
Its overlap with the branch is at most $`\lambda_{\max}(F_z)/r`$.
This spectral upper bound still allows every possible receiver map.

The crucial remaining step bounds the sum of these maximum eigenvalues
by the optimum classical code. Refine the POVM into vectors
$`v_\ell`$ with outcome labels $`y(\ell)`$ satisfying
$`\sum_\ell v_\ell v_\ell^\dagger=I_r`$. Choose a set of $`r`$
vectors with probability proportional to the squared determinant of
the matrix formed by those columns. Cauchy–Binet normalizes these
weights. For any subset of columns, the probability that the selected
set misses that subset is the determinant of the identity minus their
sum of outer products. Since the eigenvalues of this sum lie in
$`[0,1]`$, the probability of hitting the subset is at least its largest
eigenvalue.

For a report $`z`$, take the subset having weights
$`W(z\mid y(\ell))`$ above a threshold $`t`$. Integrate the hit bound
over $`0\le t\le1`$ and use subadditivity of the largest eigenvalue
under addition of Hermitian matrices. The expected maximum reporting
weight among selected labels is at least
$`\lambda_{\max}(F_z)`$. Summing over reports uses the *same* selected
set, ensuring a single classical code, rather than a different
code for each observed $`z`$. Some deterministic set attains at least
the average. The complete determinant argument and attribution of
its signaling-dimension foundation are in
[Uniform coding](../science/uniform-coding.md). They are not results
claimed to originate in Watrous.

Together these steps give an exact uniform-ensemble result, not merely
a bound for Pauli errors or for a particular reporting alphabet.

## The prior changes the recovery question

For M23–M27, take a qubit with a known binary mixture of $`I`$ and
Pauli $`Z`$, with probabilities $`p`$ and $`q=1-p`$ and
$`p\ge1/2`$. Through a binary symmetric reporting channel (BSC)
of crossover probability $`\epsilon\in[0,1/2]`$, measuring the Pauli
label creates a classical guessing task. Optimal prior-aware decoding
can ignore an unreliable report, so its success is
$`\max(p,1-\epsilon)`$ and its error is $`\min(q,\epsilon)`$.

A measurement in an equatorial phase basis of the bath gives branches
proportional to

```math
\sqrt p\,I\pm i\sqrt q\,Z .
```

Each displayed operator is unitary because the imaginary cross terms
cancel in its product with its adjoint. They describe opposite phase
rotations, rather than identifying which Pauli error occurred.
The outcomes are equiprobable and a noisy report does not identify
the rotation perfectly. Nevertheless, the receiver can align the
phase of the conditional coherence. After averaging, residual
dephasing remains, with attenuation

```math
\kappa=\sqrt{(2p-1)^2+4pq(1-2\epsilon)^2}.
```

Its entanglement fidelity is $`(1+\kappa)/2`$ and half-diamond error
is $`(1-\kappa)/2`$. This attenuation is not the probability of
successfully identifying the original Pauli label. Treating it as
such would miss the coherent correction.

At $`p=0.99,\epsilon=0.01`$, label-first recovery has error $`0.01`$,
whereas the coherent protocol has error about $`0.00039219`$.
In the joint small-$`q`$, small-$`\epsilon`$ limit, the residual error
has leading term $`4q\epsilon`$. Neither example alone proves optimality.

The converse in [Biased feedback](../science/biased-feedback.md) controls
arbitrary bath effects and CPTP corrections even when the fixed
binary-input reporting channel has a finite, asymmetric output alphabet.
Put $`a_z=W(z\mid0)`$, $`b_z=W(z\mid1)`$, and $`u=2p-1`$.
The spectral objective is convex in one effect $`E`$ with
$`0\le E\le I`$. Extreme effects are projections. For rank-one
projections on the binary bath let $`x=\mathrm{Tr}(EZ)`$, so
$`-1\le x\le1`$. Each weighted Choi branch has determinant
$`pq a_zb_z`$ and trace

```math
t_z(x)=(a_z+b_z)/2+u(a_z-b_z)x/2.
```

The largest eigenvalue of a positive two-by-two matrix of trace
$`t`$ and determinant $`D`$ is

```math
\frac{t+\sqrt{t^2-4D}}{2}.
```

At fixed nonnegative determinant this is concave on its allowable
trace interval. The trace terms sum to one. A projective measurement
in the bath's YZ plane with coordinate $`x`$ gives phase-unitary branches
whose noisy-report mixture has diagonal weight $`t_z(x)`$ and
off-diagonal coefficient of magnitude $`\sqrt{t_z(x)^2-4pq a_zb_z}`$.
A phase rotation for each delivered symbol aligns the corresponding
complex multiplier. The full corrected channel then dephases by
the sum of the magnitudes. The attained optimum is consequently

```math
F_e^\star=\frac12\left[1+
\max_{-1\le x\le1}\sum_z\sqrt{t_z(x)^2-4pq a_zb_z}\right],
\qquad \delta^\star=1-F_e^\star .
```

The scalar objective is concave, and its endpoints correspond to
the two label encodings; trivial projections correspond to deliberately
transmitting no error information. A strict coherent advantage
occurs only when the maximized value exceeds both endpoints.
For the symmetric report the two determinants agree and traces
sum to one, so equal traces from $`x=0`$ are optimal. With asymmetric
reports a tilted basis or a label-first endpoint may be optimal.
For the uniform prior $`p=q=1/2`$ the coherent protocol cannot beat
the label code, in agreement with the uniform theorem. See the
[proof and examples](../science/biased-feedback.md) for the full domain.

## Prior layers connect finite and asymptotic laws

For M28, consider an arbitrary sorted orthogonal-error prior
$`\pi_1\ge\cdots\ge\pi_r`$ and let $`\Pi_k`$ project onto its first
$`k`$ coordinates. With $`\pi_{r+1}=0`$, its diagonal prior matrix
has the layer decomposition

```math
D=\mathrm{diag}(\pi)
=\sum_{k=1}^r(\pi_k-\pi_{k+1})\Pi_k.
```

Write $`B_z`$ for each effective reporting effect. The weighted
normalized Choi spectral bound from M18 contains
$`\lambda_{\max}(\sqrt D B_z^{\mathsf T}\sqrt D)`$.
Moving the factors using equality of nonzero spectra and
applying subadditivity of the largest eigenvalue makes the
bound a sum over nested supports. Compressing the bath POVM to each
support produces a valid POVM there, so the uniform matrix bound
from M21 applies on each layer. Thus

```math
P_{\rm cl}(\pi,W)\le F_e^\star\le
\sum_{k=1}^r\alpha_k P_{\rm cl}(k,W),
\qquad \alpha_k=k(\pi_k-\pi_{k+1}).
```

The lower side is the ordinary nonuniform MAP label-first code,
while $`P_{\rm cl}(k,W)`$ is the equiprobable-message payoff. The
coefficients $`\alpha_k`$ are nonnegative and sum to one. The
layer decomposition is an algebraic bound, not a newly supplied
communication resource or a classical revelation of a type
to the receiver. For a uniform prior only one layer survives.
For an uneven prior, the bound need not be attained.
The corresponding half-diamond bounds follow from the Choi test
and label-first achievability.

For M13 and M29, let independent noise uses carry a finite orthogonal
error label with distribution $`\pi`$. An $`n`$-use error string
has Shannon entropy $`nH(\pi)`$. A memoryless reporting channel
$`W`$ has ordinary classical capacity

```math
C(W)=\max_{P_Y} I(Y:Z)
```

in bits per use. This capacity describes asymptotic reliable
communication below capacity, not exact one-use label identification.

Measure the error string, source-code a high-probability typical set,
channel-code across $`m`$ uses of $`W`$, and undo the reconstructed
tensor-product unitary. If the string is decoded incorrectly, the
half-diamond error equals the probability of incorrect inverse
correction by the orthogonality argument in M16. The total coding
failure probability tends to zero above $`m/n=H(\pi)/C(W)`$ with
a fixed positive rate margin when both quantities are positive.

The converse cannot presume that the helper reads the error label.
Instead, apply the layer bound to the sorted probability list
of length $`r^n`$ for the product prior and aggregate report
$`W^{\otimes m}`$. If $`mC(W)`$ is strictly below $`nH(\pi)`$ by a
linear margin, split the layer index at a value strictly below the
typical-set size, of order $`2^{n(H(\pi)-\eta)}`$ for a suitable
positive margin $`\eta`$. The weight of smaller layers is bounded
by the probability mass of that many most likely error words,
which vanishes by asymptotic equipartition. Every larger layer
requires uniform classical communication above the report
capacity by a positive margin. The ordinary classical strong
converse bounds their optimal success uniformly by a vanishing
quantity; the [rate proof](../science/rate.md) also gives a direct
likelihood-ratio and Chebyshev argument for this bound.

It follows that optimal entanglement fidelity tends to zero and
optimal half-diamond error to one below the threshold. This is a
**strong converse** even for collective environment measurements
and joint correction. A deterministic noise law needs no report;
a zero-capacity report with nondeterministic IID errors cannot
prevent fidelity from vanishing. The strict rate inequalities leave the critical window to the next argument.

## From the best uniform code to a code for every prior

For M28–M30, return to [Watrous, §8.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf) for fixed-length coding and the distinction between a message count and the number of channel uses. The normal approximation used in the [comparison theorem](../science/coherent-advantage.md) comes from [Hayashi, Theorem 2](https://arxiv.org/pdf/0801.2242).

Try the prior $`(1/2,1/3,1/6)`$ and one noiseless bit. Two decoded labels can cover at most $`5/6`$ of the input mass. Uniform codes have scores $`1,1,2/3`$ at sizes one, two and three. The rank bound therefore gives $`R=17/18`$. The bound leaves slack because the three uniform codes need not use the same receiver. With a paid second bit the receiver can distinguish all three labels.

The header construction groups labels by the success of a uniform code of their rank. It tells the receiver which code to use. Revisit the proof with a header of length proportional to the square root of the block length. That header shifts the second-order offset by a constant, showing why the smaller header in the construction matters.

## Transfer to a physically split environment

For M17, M18 and M30, [the mixed-bath transfer](../science/mixed-bath-transfer.md)
keeps the same effective reports and trace-one witness but fixes a physical
bath–purifier split. Read Watrous [§§2.2.1–2.2.2, 2.3.1–2.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf),
[§§3.2–3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf),
[§4.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) and
[§§6.1, 6.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf)
for channel representations, discrimination, mixed-unitary maps and separability.
The noisy identity contribution is present in every effective effect; replacement
is not announced. Arbitrary environment basis change permits the unrestricted
four-symbol optimum but may not preserve physical separability. Apply PPT
only in the physical basis. The separable four-effect construction beats
one-half fidelity analytically without proving global separable optimality
or LOCC realizability.

## Connecting the complete story

M01–M13 establish the common language; M14–M22 connect the uniform
protocol and converse; M23–M27 contrast the biased binary problem;
M28–M29 connect finite-block bounds to the asymptotic rate and strong converse; and M30 integrates the scopes and
evidence. The [model](../science/model.md) fixes the operational
assumptions and theorem domains. The [uniform](../science/uniform-coding.md),
[biased](../science/biased-feedback.md) and [rate](../science/rate.md)
pages contain the exact proofs and research attributions. Finite tests
are useful for auditing formulas and examples; they cannot establish
the all-protocol and all-dimension claims on their own.
