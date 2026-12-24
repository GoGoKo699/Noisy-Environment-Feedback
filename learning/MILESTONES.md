# Project understanding map: 30 milestones

This project-defined map organizes the scientific story into exactly
**30 milestones**, common to every reader, including an LLM. It allocates
**13 background/preliminaries milestones** and **17 narrative/innovation
milestones**. The background builds the channel, environment, measurement,
distance and classical information language; the narrative needs more room
to connect the uniform finite-code converse, biased correction, finite-block
bound, a hidden-replacement mixed-bath transfer, and asymptotic strong converse. Both phases progress from local
mathematical objects to their global operational meaning.

The single educational anchor is John Watrous's *The Theory of Quantum
Information*. The [Watrous bridge](WATROUS_BRIDGE.md) gives its verified
version, linked sections, notation translation, and the locally supplied
connections. Scientific proof files remain authoritative for exact
statements, verification and limitations.

## Route through the project

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | M01–M04 | States, references, channels, and accessible purification |
| Background/preliminaries | M05–M10 | Measurement, conditional maps, Choi normalization and channel accuracy |
| Background/preliminaries | M11–M13 | Finite classical codes, spectral calculus, and entropy/capacity |
| Narrative/innovation | M14–M22 | Exact uniform-error restoration by classical coding; all-protocol converse and attainment |
| Narrative/innovation | M23–M27 | Biased binary correction with exact general binary-input report optimization |
| Narrative/innovation | M28–M30 | General finite-block bound, rate threshold and strong converse, scientific synthesis |

## Phase I: background/preliminaries

### M01 States and data registers

**Central question.** What object is to be restored?

**Understanding target.** Interpret a positive, trace-one operator as the unknown state in the finite data register; distinguish pure vectors from their density matrices and basis-dependent coordinates from the state itself. Tracking the data dimension fixes the normalization of later formulas.

**Prerequisites.** None within this map.

**Conceptual connection.** Restoring a known calibration state is not restoring an unknown quantum channel; even a completely mixed output could pass one specially chosen calibration test.

**Canonical sources.** [Model](../science/model.md#physical-setting). Anchor: Watrous [§2.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M02 References, purification and partial trace

**Central question.** Why must a receiver preserve more than the reduced data state?

**Understanding target.** Use tensor factors to distinguish data, reference and environment. Understand pure-state purification, ordinary partial trace, and what it means for the reference to remain untouched. Recognize that reduced state equality alone does not imply equality of correlations.

**Prerequisites.** M01.

**Conceptual connection.** A maximally entangled reference tests whether an operation has erased quantum correlations, not whether the receiver owns another communication channel.

**Canonical sources.** [Physical setting](../science/model.md#physical-setting); [two exact objectives](../science/model.md#two-exact-objectives). Anchor: Watrous [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M03 Mixed-unitary channels

**Central question.** What kind of noise is being corrected?

**Understanding target.** Interpret a mixed-unitary channel as a fixed probability mixture of known unitaries, each preserving inner products and trace. Understand probabilities as input-independent and distinguish the completely positive trace-preserving mixture from a single unknown unitary.

**Prerequisites.** M01.

**Conceptual connection.** An exactly known error label identifies an inverse correction, but a mixture alone does not supply that label or any coherent environment.

**Canonical sources.** [Physical setting](../science/model.md#physical-setting). Anchor: Watrous [§§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [§4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M04 The physical dilation and accessible bath

**Central question.** Where can the helper obtain information about the noise?

**Understanding target.** Verify that the supplied isometry $`V=\sum_i\sqrt{p_i}U_i\otimes|i\rangle`$ satisfies $`V^\dagger V=I`$ and reduces to the noise channel when the bath is traced out. Distinguish access to the entire purifying environment from access to a prematurely classicalized record.

**Prerequisites.** M02, M03.

**Conceptual connection.** Different environment bases can yield coherent combinations of the same error operators; dephasing or losing an environment subsystem changes the allowed operations.

**Canonical sources.** [Physical setting](../science/model.md#physical-setting); [biased construction](../science/biased-feedback.md#constructive-attainment). Anchor: Watrous [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M05 Measurements with classical outcomes

**Central question.** What is the most general helper operation relevant to the report?

**Understanding target.** Represent a helper's classical output by positive effects $`E_y`$ summing to identity. Relate outcome probabilities to the trace pairing and understand why private randomness, internal outcomes and local ancillas can be absorbed into the resulting POVM.

**Prerequisites.** M04.

**Conceptual connection.** A general POVM is not restricted to reading the environment's preferred basis or to having orthogonal effects. Internal outcomes with no independent path to the receiver are not extra report symbols.

**Canonical sources.** [Reporting architecture](../science/model.md#reporting-architecture). Anchor: Watrous [§§2.3.1–2.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M06 Conditional maps and unconditional correction

**Central question.** How do a classical report and a quantum correction combine into a channel?

**Understanding target.** Distinguish the helper outcome $`y`$ and delivered report $`z`$ of a stochastic map $`W(z\mid y)`$. Conditional branches can decrease trace; summing all report-dependent CPTP corrections must preserve trace. Interpret classical conditioning without physically applying a transpose or selecting successful trials.

**Prerequisites.** M03, M05.

**Conceptual connection.** A report is a physical communication resource between the helper and receiver; a noiseless extra copy of the true outcome changes the architecture.

**Canonical sources.** [Reporting architecture](../science/model.md#reporting-architecture). Anchor: Watrous [§§2.2.1–2.2.2, 2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M07 Normalized Choi states

**Central question.** How can a whole channel be represented by one density operator?

**Understanding target.** Use a normalized maximally entangled vector and apply the channel to one factor. Distinguish the resulting trace-one Choi state of a CPTP map from its unnormalized Choi matrix and from subnormalized Choi branches. Understand why Choi branch traces are actual probabilities.

**Prerequisites.** M02, M03, M06.

**Conceptual connection.** A fixed normalization matters in operator inequalities: an omitted factor of the data dimension changes a fidelity bound.

**Canonical sources.** [Two exact objectives](../science/model.md#two-exact-objectives); [uniform proof, part 1](../science/uniform-coding.md#proof-part-1-reduce-arbitrary-quantum-strategies-to-an-eigenvalue-payoff). Anchor: Watrous [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M08 Orthogonality of unitary errors

**Central question.** What does Hilbert–Schmidt orthogonality buy operationally?

**Understanding target.** Derive $`\langle u_i|u_j\rangle=\mathrm{Tr}(U_i^\dagger U_j)/d`$ for the maximally entangled Choi vectors. Understand the induced isometric embedding from the error space and why an orthogonal unitary family can have at most $`d^2`$ members.

**Prerequisites.** M03, M07.

**Conceptual connection.** A wrong inverse label then has zero Choi overlap with identity; this fails for nonorthogonal unitary pairs and is not implied merely by distinct labels.

**Canonical sources.** [Uniform eigenvalue reduction](../science/uniform-coding.md#proof-part-1-reduce-arbitrary-quantum-strategies-to-an-eigenvalue-payoff); [label baseline](../science/model.md#the-classical-error-label-baseline). Anchor: Watrous [§§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M09 Entanglement fidelity as a pure-target score

**Central question.** What does the identity test measure?

**Understanding target.** Define entanglement fidelity relative to the identity as overlap of the normalized Choi state with the pure maximally entangled target. Distinguish the overlap from root fidelity and from average pure-input fidelity. Interpret a projector test as a genuine experimental probability.

**Prerequisites.** M07, M08.

**Conceptual connection.** A high overlap tests the whole channel on one important entangled input, but does not by itself establish its worst-case error.

**Canonical sources.** [Two exact objectives](../science/model.md#two-exact-objectives). Anchor: Watrous [§3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M10 Reference-inclusive channel distance

**Central question.** What must a worst-case restoration guarantee include?

**Understanding target.** Interpret half the diamond norm of the corrected channel minus identity as worst-case reference-inclusive error. Use the Choi projector to show $`\delta_\diamond\ge1-F_e`$ and the triangle inequality for an upper bound on channel mixtures.

**Prerequisites.** M02, M09.

**Conceptual connection.** Neither the norm nor the Choi score may be replaced by success on a known input. Equality between the two metrics requires a separate attainment argument, not a definition.

**Canonical sources.** [Two exact objectives](../science/model.md#two-exact-objectives). Anchor: Watrous [§§3.1.1, 3.3.1–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M11 Finite reporting codes

**Central question.** How much classical evidence does one use of a noisy report carry?

**Understanding target.** Describe a finite-message encoder, stochastic report channel and decoder. For fixed codewords, maximum-posterior decoding sums the largest message/output joint weight per report. Understand why repeated input symbols and constant encodings are permitted, and why randomization cannot improve the classical optimum.

**Prerequisites.** M06.

**Conceptual connection.** An alphabet size is neither the success probability of one use nor its asymptotic capacity. Maximum likelihood is maximum posterior only when the prior is uniform.

**Canonical sources.** [Classical error-label baseline](../science/model.md#the-classical-error-label-baseline); [uniform theorem](../science/uniform-coding.md#the-theorem). Anchor: Watrous [§1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§8.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf); the finite optimization is supplied locally.

### M12 Convexity, spectral bounds and effects

**Central question.** How are arbitrary measurements and recovery maps bounded without parameterizing them all?

**Understanding target.** Use the Rayleigh characterization of the largest eigenvalue, positivity, convexity and subadditivity. Understand that every effect in the interval $`0\le E\le I`$ is a convex combination of spectral projections. Know that trace-one positive operators give expectations at most the maximal eigenvalue and that a two-by-two spectrum is determined by trace and determinant.

**Prerequisites.** M05, M07.

**Conceptual connection.** Convex maximization can justify a reduction to projections for binary effects, but a general many-outcome POVM is not thereby proved projective. Distinguish the upper bound on a recovery score from its attainability.

**Canonical sources.** [Uniform eigenvalue bound](../science/uniform-coding.md#proof-part-1-reduce-arbitrary-quantum-strategies-to-an-eigenvalue-payoff); [biased converse](../science/biased-feedback.md#converse). Anchor: Watrous [§§1.1.3, 1.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§2.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M13 Entropy, reliable rates and typical words

**Central question.** Which quantities determine long-block reporting requirements?

**Understanding target.** Interpret Shannon entropy as the information rate of an IID source, the asymptotic equipartition property as near-equal probability on most long source words, and the classical memoryless channel capacity as maximum mutual information. Distinguish reliable communication below capacity from failure above it; relate source compression and channel coding without treating either as a free report.

**Prerequisites.** M06, M11.

**Conceptual connection.** A finite-use decoding improvement does not automatically reduce bits or channel uses per source symbol asymptotically. A strict rate inequality excludes the boundary where second-order questions matter.

**Canonical sources.** [IID reporting model](../science/rate.md#iid-errors-and-a-memoryless-noisy-report). Anchor: Watrous [§§5.1.1–5.1.2, 5.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), [§§8.1.1–8.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf); the classical channel coding and strong-converse inputs are given or attributed locally.

## Phase II: narrative/innovation

### M14 The complete operational problem

**Central question.** What may the environment helper and the data receiver actually do?

**Understanding target.** Assemble the supplied dilation, arbitrary environment POVM, finite noisy report, and conditional CPTP receiver into the all-trials channel. Count all report uses and exclude quantum communication, shared helper–receiver entanglement, an input bypass, encoding, feedback interaction, and postselection.

**Prerequisites.** M04–M06, M10, M11.

**Conceptual connection.** Distinguish the report channel from the physical noise channel, and the helper's coherent environment access from the receiver's information. A changed resource restriction needs a new theorem.

**Canonical sources.** [Model](../science/model.md). Anchor: Watrous [§§2.2.1–2.2.2, 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M15 The optimal classical code for uniform error labels

**Central question.** If the helper reads the canonical error label, what is the best use of one report?

**Understanding target.** Derive the uniform-code payoff $`P_{\rm cl}(r,W)=r^{-1}\max_{y_1,\ldots,y_r}\sum_z\max_iW(z\mid y_i)`$, including repeated codewords. Identify encoding of the measured error followed by maximum-likelihood decoding as an allowed strategy.

**Prerequisites.** M08, M11, M14.

**Conceptual connection.** The decoder can optimize each report separately once the codebook is fixed; the codebook itself must be common to all possible reports.

**Canonical sources.** [Uniform theorem](../science/uniform-coding.md#the-theorem); [classical baseline](../science/model.md#the-classical-error-label-baseline). Anchor: Watrous [§1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§8.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf).

### M16 Attaining both restoration metrics with the same code

**Central question.** Why does a classical decoding probability give a full quantum restoration guarantee here?

**Understanding target.** Apply the inverse decoded unitary to the data. Correct labels yield identity; wrong labels give zero normalized Choi overlap by M08. The corrected channel is a mixture of identity with weight of correct decoding and wrong unitaries with the remaining weight. Combine the diamond triangle inequality and Choi test to obtain exact fidelity and error for this strategy.

**Prerequisites.** M08–M10, M15.

**Conceptual connection.** The decoder chooses no state-dependent operation. The equality holds even on entangled input and does not generalize to every arbitrary channel or nonorthogonal error ensemble.

**Canonical sources.** [Uniform attainment](../science/uniform-coding.md#proof-part-3-attaining-two-objectives-with-the-same-code). Anchor: Watrous [§§3.2.1, 3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M17 Effective report effects yield a Choi branch

**Central question.** How do arbitrary coherent detectors enter the uniform converse?

**Understanding target.** Aggregate helper effects into $`F_z=\sum_yW(z\mid y)E_y`$. Contract the purified Choi vector with this effect to obtain $`\sigma_z=L F_z^T L^\dagger/r`$, with $`L`$ the error-to-Choi isometry. Keep the branch trace and its eigenvalues consistent with the Choi normalization.

**Prerequisites.** M06–M08, M14.

**Conceptual connection.** The transpose represents a fixed-basis algebraic contraction, not a physical operation. Off-diagonal terms in an effect can create coherent conditional branches; discarding them is not assumed in the converse. In the [mixed-bath transfer](../science/mixed-bath-transfer.md#effective-noisy-effects), apply the same contraction to a physical detector: the effective effect retains an identity term from hidden replacement.

**Canonical sources.** [Uniform eigenvalue reduction](../science/uniform-coding.md#proof-part-1-reduce-arbitrary-quantum-strategies-to-an-eigenvalue-payoff). Anchor: Watrous [§§2.2.2, 2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M18 A trace-one score bounds arbitrary CPTP recovery

**Central question.** Why is every receiver strategy covered by a largest-eigenvalue bound?

**Understanding target.** Pull the Choi target projector backward through the adjoint receiver map. Verify that the score $`H_z`$ is positive and has trace one because the receiver preserves trace, not because it is unital. Bound its overlap with the branch by the branch's maximum eigenvalue and sum over reports.

**Prerequisites.** M09, M12, M17.

**Conceptual connection.** The spectral upper bound includes nonunitary recovery and private receiver ancillas. In the [unrestricted mixed-bath optimum](../science/mixed-bath-transfer.md#exact-global-optimum-without-separability), use a pure-state discrimination SDP and concavity, and check that real quaternion witnesses are unitary. It need not be tight separately for every effect; the final converse need only bound all attainable strategies.

**Canonical sources.** [Uniform eigenvalue reduction](../science/uniform-coding.md#proof-part-1-reduce-arbitrary-quantum-strategies-to-an-eigenvalue-payoff). Anchor: Watrous [§1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M19 A random frame from a refined POVM

**Central question.** How can a quantum measurement be converted into a candidate classical code?

**Understanding target.** Refine effects into rank-one columns carrying their original outcome labels. The columns form a frame whose outer products sum to identity. Choose an $`r`$-column set with probability proportional to squared volume; verify normalization by Cauchy–Binet and that selected outcome labels define a valid codebook of size $`r`$.

**Prerequisites.** M12, M15, M18.

**Conceptual connection.** The determinant distribution is a proof device, not an extra experiment, a communicating device, or a claim that the original measurement is projective.

**Canonical sources.** [Random frame rounding](../science/uniform-coding.md#proof-part-2-one-random-frame-rounds-all-receiver-outcomes). Anchor: Watrous [§§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); the volume sampling argument is supplied locally.

### M20 Threshold hit probabilities

**Central question.** Why does the selected codebook have a good maximum-weight label for each report?

**Understanding target.** For a subset of frame columns, use Cauchy–Binet to identify its miss probability with a determinant of the complement. Bound the hit probability below by the subset sum's maximum eigenvalue. Group columns with $`W(z\mid y)`$ above a threshold, and integrate the hit probability over that threshold to represent the expected maximum weight.

**Prerequisites.** M12, M19.

**Conceptual connection.** A maximum-weight label can change with the delivered report, but the sampled frame does not. The estimate must retain the expected maximum, not the maximum of individual expectations.

**Canonical sources.** [Random frame rounding](../science/uniform-coding.md#proof-part-2-one-random-frame-rounds-all-receiver-outcomes). Anchor: Watrous [§§1.1.3, 1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); the threshold argument is supplied locally.

### M21 One code controls the sum over all reports

**Central question.** How does a per-report spectral estimate become a single classical optimum?

**Understanding target.** Use the layer-cake representation of each weighted effect as an integral of threshold sums and subadditivity of maximum eigenvalue. Sum over reports before choosing a frame whose aggregate payoff is at least its average. Bound the full quantum overlap by the best classical code payoff.

**Prerequisites.** M18, M20.

**Conceptual connection.** This step is stronger than choosing a favorable detector or a different code after seeing each report. Locate the connection to the inherited signaling-dimension theorem without mistaking it for the whole recovery result.

**Canonical sources.** [Random frame rounding](../science/uniform-coding.md#proof-part-2-one-random-frame-rounds-all-receiver-outcomes); [alternative derivation](../science/uniform-coding.md#alternative-derivation-from-the-signaling-dimension-theorem). Anchor: Watrous [§§1.1.3, 1.2.1–1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); the rounding and reduction are supplied locally.

### M22 The exact uniform finite-report law

**Central question.** What does the attained converse tell us about coherent environment access?

**Understanding target.** Join M16 and M21 to conclude that the optimal fidelity is $`P_{\rm cl}(r,W)`$ and the minimum half-diamond error is $`1-P_{\rm cl}(r,W)`$. Check noiseless alphabets, uninformative reports, and product error families while keeping aggregate reporting costs labeled. Recognize teleportation as a particular supplied isometry, not an extra shared-entanglement grant.

**Prerequisites.** M14, M16, M21.

**Conceptual connection.** Full bath coherence is permitted but cannot beat canonical label-first coding for a uniform orthogonal prior. The equality does not claim efficient code optimization or a bound for arbitrary biased priors.

**Canonical sources.** [Uniform theorem](../science/uniform-coding.md); [examples](../science/uniform-coding.md#examples); [scope and attribution](../science/uniform-coding.md#scope-and-attribution). Anchor: Watrous [§§3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), [§4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M23 The biased classical baseline

**Central question.** What changes once identity and phase-flip errors have unequal probabilities?

**Understanding target.** For the prior $`p\ge1/2`$ on identity and $`q=1-p`$ on phase flip, calculate the optimal label-first score through a binary symmetric report of crossover $`\epsilon`$. The receiver can use its prior instead of a misleading report, so success is $`\max(p,1-\epsilon)`$ and error $`\min(q,\epsilon)`$.

**Prerequisites.** M11, M15–M16, M22.

**Conceptual connection.** The fair-prior case from M22 does not prohibit improvement at a biased prior. The proper competitor is the best label-first code and posterior decoder, not one that blindly trusts the reported bit.

**Canonical sources.** [Biased binary symmetric formula](../science/biased-feedback.md#binary-symmetric-report-a-closed-formula); [classical baseline](../science/model.md#the-classical-error-label-baseline). Anchor: Watrous [§1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M24 Coherent detector branches become phase rotations

**Central question.** What can the helper measure instead of the original error label?

**Understanding target.** Start with a binary-bath orthonormal basis in its YZ plane, parameterized by a real coordinate $`x\in[-1,1]`$. The corresponding Kraus operators combine identity and phase flip with imaginary relative coefficients and are proportional to phase unitaries. The equatorial case yields opposite rotations with balanced probabilities.

**Prerequisites.** M04–M06, M23.

**Conceptual connection.** Noise histories depend on how the accessible purification is measured. A coherent measurement can turn rare large phase corrections into frequent small rotations, without learning the unknown input.

**Canonical sources.** [Biased constructive attainment](../science/biased-feedback.md#constructive-attainment). Anchor: Watrous [§§2.2.2, 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [§4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M25 Phase alignment after an arbitrary binary-input report

**Central question.** How does a receiver use an imperfect report about those rotations?

**Understanding target.** For each delivered symbol, combine the two phase branches weighted by its report-channel likelihoods. Separate the conditional diagonal weight from its complex off-diagonal multiplier. Align the phase of that multiplier using a receiver Z rotation. The summed map is dephasing, with coherence attenuation equal to the sum of multiplier magnitudes.

**Prerequisites.** M06, M10, M24.

**Conceptual connection.** The receiver corrects a conditional phase, not a guessed original Pauli error. Residual attenuation and failure to guess a label are different quantities.

**Canonical sources.** [Biased constructive attainment](../science/biased-feedback.md#constructive-attainment). Anchor: Watrous [§§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [§3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M26 The exact binary-input converse

**Central question.** Why is no more general detector or receiver needed for the biased binary problem?

**Understanding target.** Reduce the binary measurement to an effect $`E`$ and its complement. Apply the weighted Choi spectral bound and convexity to restrict maximization to projections. For rank-one effects parameterized by $`x`$, each report branch determinant is fixed and trace affine in $`x`$. Use the two-by-two maximum-eigenvalue formula and concavity to obtain a scalar optimization matching M25. Treat trivial projections and endpoint cases.

**Prerequisites.** M12, M18, M24–M25.

**Conceptual connection.** General reporting outputs can select a tilted coherent basis or an endpoint. The result is for binary input to the reporting channel and a binary dephasing prior, not an unconstrained characterization of all biased ensembles.

**Canonical sources.** [Asymmetric-channel theorem](../science/biased-feedback.md#model-and-the-exact-asymmetric-channel-law); [converse](../science/biased-feedback.md#converse); [criterion for a coherent basis](../science/biased-feedback.md#is-a-coherent-basis-required). Anchor: Watrous [§§1.1.3, 1.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§2.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M27 The symmetric case and multiplicative suppression

**Central question.** When does coherence give a strict advantage over every error-label-first strategy?

**Understanding target.** For the symmetric report use equal report-branch determinants and trace symmetry to show the equatorial choice is optimal. Obtain $`\delta^\star=(1-\sqrt{1-16pq\epsilon(1-\epsilon)})/2`$. Compare to M23 across the interior and boundaries, and derive the joint small-$`q,\epsilon`$ leading term $`4q\epsilon`$.

**Prerequisites.** M23, M25–M26.

**Conceptual connection.** The small-noise improvement controls full channel restoration, not just one chosen input. An erasure or strongly asymmetric link need not give the same gain. This is a resource-matched exact comparison, not a fault-tolerance threshold or hardware estimate.

**Canonical sources.** [Binary symmetric report](../science/biased-feedback.md#binary-symmetric-report-a-closed-formula); [asymmetric-basis criterion](../science/biased-feedback.md#is-a-coherent-basis-required). Anchor: Watrous [§1.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M28 A general finite-block bound from prior layers

**Central question.** How can the uniform theorem constrain a nonuniform orthogonal-error ensemble?

**Understanding target.** Sort the error prior and decompose its diagonal matrix into weighted nested projections. Move the diagonal prior between the two factors of a positive product, use maximum-eigenvalue subadditivity, and compress the bath POVM to each nested support. Apply M21 on every compressed space to derive the weighted uniform-code upper bound, compared against the nonuniform label-first lower bound. Use monotonicity and a random permutation of the first i labels to derive the rank and logarithmic bounds. Explain why M27 makes the quadratic power sharp.

**Prerequisites.** M12, M18, M21–M22, M26.

**Conceptual connection.** The spectral prior decomposition is used only to prove a bound; it is not a supplied type label or extra report. The uniform and deterministic cases collapse to equalities, whereas biased finite-block cases can leave a gap.

**Canonical sources.** [Rank comparison](../science/coherent-advantage.md#one-classical-number-bounds-both-scores) and [General finite-block bounds](../science/rate.md#general-finite-block-bounds). Anchor: Watrous [§1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [§1.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M29 The exact IID reporting threshold and strong converse

**Central question.** Does coherent finite-shot improvement reduce the asymptotic first-order number of reports?

**Understanding target.** For IID orthogonal errors and a fixed memoryless report, combine typical-set source coding, below-capacity classical channel coding and inverse-unitary correction above the ratio $`H(\pi)/C(W)`$. Below that ratio, use M28 for the sorted product prior: asymptotic equipartition bounds the weight on small layers, and the classical strong converse (or its local likelihood-ratio bound) makes every larger layer's best success vanish uniformly. Conclude fidelity tends to zero and minimum half-diamond error to one. Include the zero entropy and zero capacity cases.

**Prerequisites.** M13, M16, M22, M28.

**Conceptual connection.** The converse covers arbitrary joint detectors and jointly acting receivers; it does not assume that they reveal classical error words. At the threshold, group labels by success probability. Charge a header whose length is negligible on the square-root scale. Prove that the uniform-code success changes by a vanishing amount at every rank when those uses are removed. Explain where positive minimum dispersion enters.

**Canonical sources.** [Same-budget theorem](../science/coherent-advantage.md#the-same-number-of-report-uses) and [IID report theorem](../science/rate.md#iid-errors-and-a-memoryless-noisy-report); [achievability](../science/rate.md#achievability-ordinary-source-and-channel-coding); [strong converse](../science/rate.md#strong-converse-collective-detectors-do-not-defeat-the-rate-threshold); [degenerate cases](../science/rate.md#degenerate-cases). Anchor: Watrous [§§5.1.1–5.1.2, 5.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), [§§8.1.1–8.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf); the classical strong-converse argument is supplied locally.

### M30 The complete scientific story

**Central question.** Under what conditions can environmental detector choice trade off against classical report reliability?

**Understanding target.** Connect uniform orthogonality and the finite classical-code law, the strict coherent binary advantage and its exact restricted domain, the quadratic limit on improvement, the strong converse and the common second-order success profile. Use the harmonic sum bound to compare log rank and surprisal. Explain how the physical two-qubit PPT constraint allows a nonprojective hidden-replacement witness beating one-half without settling its exact optimum. Distinguish exact one-/aggregate-use optimum from asymptotic vanishing error, complete channel restoration from preserving one state, and full-bath access from an already classical environment. Identify the inherited channel, measurement, signaling-dimension and coding ingredients and their project-specific combinations.

**Prerequisites.** M14, M22, M27–M29.

**Conceptual connection.** Explain why a finite-shot advantage is compatible with an unchanged first-order reporting threshold. Assess which theorem ceases to apply if the ensemble is nonorthogonal, purification is incomplete, the receiver gets extra quantum resources, or the minimum dispersion vanishes. Matching finite numerical checks do not replace universal proofs, establish experimental feasibility, or exhaustively certify novelty.

**Canonical sources.** [Model](../science/model.md); [uniform coding](../science/uniform-coding.md); [biased feedback](../science/biased-feedback.md); [rate](../science/rate.md), [threshold profile](../science/coherent-advantage.md#at-the-entropy-threshold); [mixed-bath transfer](../science/mixed-bath-transfer.md). Anchor: [Watrous bridge](WATROUS_BRIDGE.md), integrating the targeted sections above.
