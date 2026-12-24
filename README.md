# Noisy Environment Feedback
**How much can a coherent measurement of the environment improve quantum error correction when the classical report is noisy?**

If the best classical code for the error labels fails with probability $`e`$, every coherent detector has entanglement infidelity and half-diamond error at least $`e^2/2`$. A biased phase flip attains the quadratic power. With many uses of a fixed finite memoryless report channel of positive capacity and positive minimum dispersion, the additive advantage vanishes uniformly over all error priors.

The [proof and coding construction](science/coherent-advantage.md) count the short message identifying the code inside the same reporting budget. They also give the success probability at the entropy threshold, including when two capacity-achieving inputs have different dispersions.

## Results

- **Uniform orthogonal errors:** with full access to the supplied environment, arbitrary environment measurement and arbitrary recovery, the optimal entanglement fidelity is exactly the optimal classical maximum-likelihood coding success of the same number of equiprobable messages through the report channel. The optimal reference-inclusive half-diamond error is one minus that success. No collective quantum measurement can beat the classical code in this model.
- **Biased errors:** the uniform theorem does not extend unchanged to nonuniform error probabilities. For a biased qubit phase flip and a binary symmetric report, coherent environment measurement and phase alignment give a sharp global optimum, strictly improving on label-first correction for interior bias and noise. At phase-flip probability 0.01 and report crossover 0.01, the optimized half-diamond error is about 0.0003922 instead of 0.01.
- **Beyond the symmetric binary case:** a one-dimensional concave optimization solves biased qubit phase flips for any binary-input discrete memoryless report channel. A spectrum-layer bound applies to general nonuniform orthogonal errors and yields the first-order iid entropy/capacity threshold, including a strong converse below threshold.

- **Physical detector restriction and hidden replacement:** a biased four-error partial-SWAP example has exact unrestricted four-symbol optimum $`(6+\sqrt8)/16`$. Four separable nonprojective effects attain entanglement fidelity 0.501259068720882, above one-half and the fixed local Z/X optimum of 0.493125892865949. The exact separable optimum remains open. This [mixed-bath transfer](science/mixed-bath-transfer.md) is a joint result with [Mixed-Bath-Feedback-Recovery](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery).

The model counts all trials and one use of the specified aggregate report channel. It assumes the complete supplied purifying environment, known orthogonal unitary errors and ideal processing. It adds neither a noiseless quantum/classical link nor protected storage for the input. The inherited signaling-dimension theorem and earlier environment-assisted correction/no-knowledge feedback are credited; the focus here is their operational consequences under finite noisy reporting.

## Read the results

Run `python verification/verify_results.py` with NumPy installed for the full finite suite.

- [Scientific account](science/README.md) — model, theorem, biased optimum, mixed-bath transfer, and repeated-error rate.
- [Reproduce the calculations](verification/README.md) — deterministic finite-dimensional tests and numerical examples.
- [Learning route](learning/README.md) — 30 milestones from the mathematical foundations to the results.
- [Related work and attribution](references/RELATED_WORK.md).
- [Machine-readable reading guide](llms.txt).

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
